"""Veille SRN-901 / SRN-820 (Seragon) - ne rapporte que le NOUVEAU.

Sources surveillees :
  1. Google Patents (recherche plein texte SRN-820 / SRN-901)  -> brevets
  2. ClinicalTrials.gov API v2                                  -> essais cliniques
  3. Europe PMC                                                 -> publications
  4. seragon.com (empreinte de la page d'accueil)               -> annonces
  5. Fight Aging! (flux RSS)                                    -> analyses critiques

Usage :  python veille_srn.py
Etat   :  veille_srn_etat.json (cree au premier passage = etablit la base)
"""
import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
ETAT = ICI / "veille_srn_etat.json"
UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36",
    "Accept": "application/json, text/html, */*",
}


def ouvrir(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def articles():
    """Retourne (items, indisponibles)."""
    items, ko = [], []

    # 1. Europe PMC
    for q in ['"SRN-901" OR "SRN-820"']:
        try:
            d = json.loads(
                ouvrir(
                    "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&pageSize=20&query="
                    + urllib.parse.quote(q)
                )
            )
            for r in d.get("resultList", {}).get("result", []):
                ident = r.get("id") or r.get("doi") or r.get("title", "")
                items.append(
                    {
                        "id": "pmc:" + str(ident),
                        "src": "Europe PMC",
                        "titre": (r.get("title") or "")[:140],
                        "date": r.get("pubYear") or "",
                        "url": "https://doi.org/" + (r.get("doi") or ""),
                    }
                )
        except Exception as e:  # noqa: BLE001
            ko.append("Europe PMC: %s" % e)

    # 2. ClinicalTrials.gov
    for term in ["SRN-901", "SRN-820", "Seragon"]:
        try:
            d = json.loads(
                ouvrir(
                    "https://clinicaltrials.gov/api/v2/studies?pageSize=10&query.term="
                    + urllib.parse.quote(term)
                )
            )
            for s in d.get("studies", []):
                ps = s.get("protocolSection", {})
                nct = ps.get("identificationModule", {}).get("nctId", "")
                items.append(
                    {
                        "id": "nct:" + nct,
                        "src": "ClinicalTrials.gov [%s]" % term,
                        "titre": (ps.get("identificationModule", {}).get("briefTitle") or "")[:140],
                        "date": ps.get("statusModule", {}).get("startDateStruct", {}).get("date", ""),
                        "url": "https://clinicaltrials.gov/study/" + nct,
                    }
                )
        except Exception as e:  # noqa: BLE001
            ko.append("ClinicalTrials (%s): %s" % (term, e))

    # 3. Google Patents
    for q in ['q="SRN-820"', 'q="SRN-901"']:
        ok = False
        for _ in range(3):
            try:
                d = json.loads(
                    ouvrir(
                        "https://patents.google.com/xhr/query?url=" + urllib.parse.quote(q)
                    )
                )
                ok = True
                res = d.get("results", {})
                grappes = res.get("cluster", [])
                for cl in grappes[:1]:
                    for r in cl.get("result", [])[:25]:
                        p = r.get("patent", {})
                        pn = p.get("publication_number", "")
                        items.append(
                            {
                                "id": "pat:" + pn,
                                "src": "Google Patents [%s]" % q,
                                "titre": (p.get("title") or "")[:140],
                                "date": p.get("publication_date", ""),
                                "url": "https://patents.google.com/patent/" + pn,
                            }
                        )
                break
            except Exception as e:  # noqa: BLE001
                if "503" in str(e):
                    time.sleep(8)
                    continue
                ko.append("Google Patents (%s): %s" % (q, e))
                break
        if not ok:
            ko.append("Google Patents (%s): rate-limit 503, a relancer" % q)

    # 4. seragon.com (empreinte)
    try:
        html = ouvrir("https://www.seragon.com/")
        empreinte = hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]
        items.append(
            {
                "id": "web:seragon:" + empreinte,
                "src": "seragon.com",
                "titre": "Page d'accueil modifiee (empreinte %s)" % empreinte,
                "date": time.strftime("%Y-%m-%d"),
                "url": "https://www.seragon.com/",
            }
        )
    except Exception as e:  # noqa: BLE001
        ko.append("seragon.com: %s" % e)

    # 5. Fight Aging! RSS
    try:
        flux = ouvrir("https://www.fightaging.org/feed/")
        for bloc in re.findall(r"<item>(.*?)</item>", flux, re.S)[:30]:
            tm = re.search(r"<title><!\[CDATA\[(.*?)\]\]></title>", bloc, re.S)
            lien = re.search(r"<link>(.*?)</link>", bloc, re.S)
            date = re.search(r"<pubDate>(.*?)</pubDate>", bloc, re.S)
            titre = tm.group(1) if tm else ""
            if re.search(r"SRN|Seragon", titre, re.I):
                items.append(
                    {
                        "id": "fa:" + (lien.group(1) if lien else titre)[:120],
                        "src": "Fight Aging!",
                        "titre": titre[:140],
                        "date": date.group(1) if date else "",
                        "url": lien.group(1) if lien else "https://www.fightaging.org/",
                    }
                )
    except Exception as e:  # noqa: BLE001
        ko.append("Fight Aging!: %s" % e)

    return items, ko


def principal():
    items, ko = articles()

    # 6. EPO OPS (seulement si des identifiants sont configures)
    try:
        from veille_epo_ops import collecter as collecter_ops

        ops_items, ops_ko = collecter_ops()
        items.extend(ops_items)
        ko.extend(ops_ko)
    except Exception as e:  # noqa: BLE001
        ko.append("EPO OPS: module indisponible (%s)" % str(e)[:100])

    deja = set()
    if ETAT.exists():
        try:
            deja = set(json.loads(ETAT.read_text(encoding="utf-8")).get("vus", []))
        except Exception:  # noqa: BLE001
            deja = set()

    nouveau = [i for i in items if i["id"] not in deja]
    premier = not ETAT.exists()

    print("=" * 72)
    print("VEILLE SRN-901 / SRN-820 -", time.strftime("%Y-%m-%d %H:%M"))
    print("=" * 72)
    if premier:
        print("Premier passage : la base est etablie (%d references)." % len(items))
    elif nouveau:
        print("%d NOUVEAU(X) :" % len(nouveau))
    else:
        print("Rien de nouveau.")

    for i in nouveau:
        print("\n[%s] %s" % (i["src"], i["date"]))
        print("  ", i["titre"])
        print("  ", i["url"])

    if ko:
        print("\nSources en echec (a relancer) :")
        for k in ko:
            print("  -", k)

    if premier or nouveau:
        ETAT.write_text(
            json.dumps({"vus": sorted(deja | {i["id"] for i in items})}, ensure_ascii=False, indent=1),
            encoding="utf-8",
        )
        print("\nEtat enregistre dans", ETAT.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
