"""Regenere les fiches GeneProof en theme clair, coherent avec la page /genetics/."""
import sqlite3
from pathlib import Path

import geneproof as gp

SORTIE = Path(__file__).resolve().parent / "fiches"
SORTIE.mkdir(parents=True, exist_ok=True)

UNIVERS = {
    "SIRT1": ("Énergie cellulaire", "#b45309", "#fff7ea"),
    "MTOR": ("Autophagie", "#047857", "#ecfdf5"),
    "TP53": ("Sénescence", "#be123c", "#fff1f3"),
    "GCLC": ("Défense antioxydante", "#1d4ed8", "#eff5ff"),
    "NFE2L2": ("Défense antioxydante", "#1d4ed8", "#eff5ff"),
    "IGF1R": ("Signalisation", "#6d28d9", "#f6f2ff"),
    "FOXO3": ("Longévité", "#0e6b4e", "#e8f5ef"),
    "KEAP1": ("Défense antioxydante", "#1d4ed8", "#eff5ff"),
}


def html_clair(d):
    import html as H

    nom = d["gene"]
    univers, couleur, fond = UNIVERS.get(nom, ("Longévité", "#0e6b4e", "#e8f5ef"))

    def ul(items):
        return "".join("<li>%s</li>" % H.escape(str(x)) for x in items)

    stats = [
        ("Expériences de durée de vie", d["n_experiences"]),
        ("Associations humaines", d["n_associations"]),
        ("Hallmarks documentés", len(d["hallmarks"])),
        ("Critères", len(d["criteria"])),
    ]
    blocs = "".join(
        "<div><b>%s</b><span>%s</span></div>" % (v, k) for k, v in stats)
    effets = "".join("<li><b>%s</b> — %d</li>" % (H.escape(k), v) for k, v in (d["effets"] or {}).items()) or "<li>Aucune expérience publiée dans OpenGenes.</li>"
    pct = "".join("<li><b>%s</b> : %+.1f %%</li>" % (H.escape(o), p) for o, p in d["pct"]) or "<li>—</li>"
    hall = "".join("<li>%s</li>" % H.escape(x) for h in d["hallmarks"]
                   for x in [y.strip().strip("'") for y in str(h).split(",")] if x) or "<li>—</li>"
    crit = "".join("<li>%s</li>" % H.escape(x) for cr in d["criteria"]
                   for x in [y.strip().strip("'") for y in str(cr).split(",")] if x) or "<li>—</li>"
    stats_html = "<ul>%s</ul>" % ul(["%s : %d" % (k, v) for k, v in stats])
    return """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>GeneProof — {gene} · preuves de longévité</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
  :root{{--ink:#12211b;--muted:#5a6a63;--line:#e4e8e1;--bg:#fbfbf8;--green:#0e6b4e;--acc:{couleur};--acc-soft:{fond}}}
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,system-ui,sans-serif}}
  a{{color:var(--green);text-decoration:none}} a:hover{{text-decoration:underline}}
  .wrap{{max-width:860px;margin:0 auto;padding:0 24px}}
  nav{{border-bottom:1px solid var(--line);background:rgba(251,251,248,.94);backdrop-filter:blur(8px);position:sticky;top:0;z-index:20}}
  nav .wrap{{display:flex;justify-content:space-between;align-items:center;padding:14px 24px;font-size:14px;font-weight:700}}
  main{{padding:52px 0 30px}}
  .badge{{display:inline-flex;font-size:12px;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;padding:7px 12px;border-radius:999px;background:var(--acc-soft);color:var(--acc)}}
  h1{{font-size:clamp(32px,5vw,46px);letter-spacing:-1.2px;margin:16px 0 8px;font-weight:850}}
  .sous{{color:var(--muted);margin:0 0 28px;font-size:15.5px}}
  .stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:26px 0 36px}}
  .stats div{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px}}
  .stats b{{display:block;font-size:28px;font-weight:850;letter-spacing:-1px;color:var(--acc)}}
  .stats span{{font-size:12.5px;color:var(--muted)}}
  h2{{font-size:20px;margin:34px 0 10px;letter-spacing:-.3px;border-bottom:1px solid var(--line);padding-bottom:8px}}
  ul{{padding-left:20px;color:#3c4d45}} li{{margin:5px 0}}
  .note{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;color:#4a5b53;font-size:14px;margin-top:34px}}
  .cta{{margin:34px 0 6px;display:flex;gap:12px;flex-wrap:wrap}}
  .btn{{display:inline-flex;padding:13px 20px;border-radius:11px;font-weight:750;font-size:15px;border:1px solid var(--line);background:#fff;color:var(--ink)}}
  .btn-p{{background:var(--green);color:#fff;border-color:var(--green)}}
  footer{{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 40px;color:var(--muted);font-size:13px}}
  @media(max-width:760px){{.stats{{grid-template-columns:1fr 1fr}}}}
</style></head><body>
<nav><div class="wrap"><a href="/genetics/">← GeneProof</a><a href="https://cryptofuturetech.org/">Crypto Future Tech</a></div></nav>
<main class="wrap">
  <span class="badge">Univers · {univers}</span>
  <h1>{gene}</h1>
  <p class="sous">Fiche de preuves publiées. Source : base OpenGenes. Documentation de recherche — pas un avis médical.</p>
  <div class="stats">{blocs}</div>
  <h2>Effets observés sur la durée de vie</h2><ul>{effets}</ul>
  <h2>Effet moyen (expériences positives)</h2><ul>{pct}</ul>
  <h2>Hallmarks du vieillissement</h2><ul>{hall}</ul>
  <h2>Critères de vieillissement</h2><ul>{crit}</ul>
  <h2>Ce que cette fiche ne dit pas</h2>
  <ul>
    <li>Ce n'est pas un avis médical.</li>
    <li>Ce n'est pas une prédiction individuelle.</li>
    <li>L'absence d'expérience dans OpenGenes ne veut pas dire absence de rôle biologique.</li>
  </ul>
  <div class="cta">
    <a class="btn btn-p" href="https://www.paypal.com/ncp/payment/PLB-MBCNYC7SBK48">Commander une fiche — 19 €</a>
    <a class="btn" href="/genetics/#offres">Voir les offres</a>
  </div>
  <div class="note">Chiffres interrogés dans la base OpenGenes le {date}. Une case vide est une absence de donnée, pas une absence d'effet.</div>
</main>
<footer><div class="wrap">Crypto Future Tech · Unité de recherche génétique · Genève · documentation de recherche, pas un dispositif médical.</div></footer>
</body></html>""".format(gene=nom, univers=univers, couleur=couleur, fond=fond,
                          blocs=blocs, effets=effets, pct=pct, hall=hall, crit=crit,
                          date=__import__("datetime").date.today().isoformat())


def principal():
    con = sqlite3.connect(gp.DB)
    genes = ["FOXO3", "SIRT1", "IGF1R", "TP53", "GCLC", "MTOR", "NFE2L2", "KEAP1"]
    for gene in genes:
        d = gp.lire_gene(con, gene)
        (SORTIE / (gene + ".html")).write_text(html_clair(d), encoding="utf-8")
        (SORTIE / (gene + ".md")).write_text(gp.markdown(d), encoding="utf-8")
        print("fiche claire :", gene)
    print("fait")


if __name__ == "__main__":
    principal()
