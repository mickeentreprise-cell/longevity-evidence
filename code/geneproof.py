"""GeneProof — fiche de preuves de longevite par gene, a partir de la base OpenGenes locale.

Sources 100 % publiques : OpenGenes (lifespan_change, gene_hallmarks, gene_criteria,
longevity_associations). Aucune promesse medicale : ce sont des comptages d'experiences
publiees.

Usage :
    python geneproof.py                     # genes par defaut
    python geneproof.py FOXO3 MTOR SIRT1
"""
import json
import sqlite3
import sys
from pathlib import Path

WS = Path(r"C:\Users\micke\Documents\deepseek-harness\default-workspace")
DB = next(WS.glob("longevity-genie/_hf/hub/**/opengenes/open_genes.sqlite"), None)
SORTIE = Path(__file__).resolve().parent / "fiches"
SORTIE.mkdir(parents=True, exist_ok=True)

GENES = ["FOXO3", "MTOR", "SIRT1", "IGF1R", "TP53", "NFE2L2", "KEAP1", "GCLC"]


def lire_gene(con, gene):
    c = con.cursor()
    d = {"gene": gene}
    d["n_experiences"] = c.execute("SELECT COUNT(*) FROM lifespan_change WHERE HGNC=?", (gene,)).fetchone()[0]
    d["effets"] = {k: v for k, v in c.execute(
        "SELECT effect_on_lifespan, COUNT(*) FROM lifespan_change WHERE HGNC=? GROUP BY effect_on_lifespan", (gene,))}
    d["organismes"] = {k: v for k, v in c.execute(
        "SELECT model_organism, COUNT(*) FROM lifespan_change WHERE HGNC=? GROUP BY model_organism ORDER BY 2 DESC", (gene,))}
    d["methodes"] = {k: v for k, v in c.execute(
        "SELECT intervention_method, COUNT(*) FROM lifespan_change WHERE HGNC=? GROUP BY intervention_method ORDER BY 2 DESC LIMIT 5", (gene,))}
    d["pct"] = [(row[0], round(row[1], 1)) for row in c.execute(
        "SELECT model_organism, AVG(lifespan_percent_change_median) FROM lifespan_change "
        "WHERE HGNC=? AND effect_on_lifespan LIKE '%increases%' AND lifespan_percent_change_median IS NOT NULL "
        "GROUP BY model_organism ORDER BY 2 DESC", (gene,)) if row[1] is not None]
    d["hallmarks"] = [r[0] for r in c.execute("SELECT [hallmarks of aging] FROM gene_hallmarks WHERE HGNC=?", (gene,)) if r[0]]
    d["criteria"] = [r[0] for r in c.execute("SELECT criteria FROM gene_criteria WHERE HGNC=?", (gene,)) if r[0]]
    d["n_associations"] = c.execute("SELECT COUNT(*) FROM longevity_associations WHERE HGNC=?", (gene,)).fetchone()[0]
    d["associations"] = [(r[0], r[1], r[2]) for r in c.execute(
        "SELECT [polymorphism type], ethnicity, doi FROM longevity_associations WHERE HGNC=? LIMIT 4", (gene,))]
    d["dois"] = [r[0] for r in c.execute(
        "SELECT DISTINCT doi FROM lifespan_change WHERE HGNC=? AND doi IS NOT NULL LIMIT 5", (gene,)) if r[0]]
    return d


def statut(d):
    if d["n_experiences"] == 0:
        return "AUCUNE EXPERIENCE DE DUREE DE VIE PUBLIEE dans OpenGenes"
    return "%d experiences de duree de vie" % d["n_experiences"]


def markdown(d):
    l = ["# GeneProof — %s" % d["gene"], ""]
    l.append("## Statut des preuves")
    l.append("")
    l.append("| Indicateur | Valeur |")
    l.append("|---|---|")
    l.append("| Expériences de durée de vie | **%d** |" % d["n_experiences"])
    l.append("| Associations de longévité humaine | **%d** |" % d["n_associations"])
    l.append("| Hallmarks documentés | %d |" % len(d["hallmarks"]))
    l.append("| Critères de vieillissement | %d |" % len(d["criteria"]))
    if d["effets"]:
        l.append("")
        l.append("## Effets observés")
        for k, v in d["effets"].items():
            l.append("- %s : %d expérience(s)" % (k, v))
    if d["organismes"]:
        l.append("")
        l.append("## Organismes modèles")
        for k, v in list(d["organismes"].items())[:6]:
            l.append("- %s : %d" % (k, v))
    if d["pct"]:
        l.append("")
        l.append("## Effet moyen sur la durée de vie (expériences positives)")
        for org, pct in d["pct"]:
            l.append("- %s : **%+.1f %%**" % (org, pct))
    if d["methodes"]:
        l.append("")
        l.append("## Types d'intervention")
        for k, v in d["methodes"].items():
            l.append("- %s : %d" % (k, v))
    if d["hallmarks"]:
        l.append("")
        l.append("## Hallmarks du vieillissement (OpenGenes)")
        for h in d["hallmarks"]:
            for x in str(h).split(","):
                x = x.strip().strip("'")
                if x:
                    l.append("- %s" % x)
    if d["criteria"]:
        l.append("")
        l.append("## Critères (OpenGenes)")
        for cr in d["criteria"]:
            for x in str(cr).split(","):
                x = x.strip().strip("'")
                if x:
                    l.append("- %s" % x)
    if d["associations"]:
        l.append("")
        l.append("## Associations génétiques humaines (extrait)")
        for ptype, eth, doi in d["associations"]:
            l.append("- %s — %s — %s" % (ptype, eth or "?", doi or ""))
    if d["dois"]:
        l.append("")
        l.append("## Références (extrait)")
        for doi in d["dois"]:
            l.append("- https://doi.org/%s" % doi)
    l.append("")
    l.append("## Ce que cette fiche ne dit pas")
    l.append("")
    l.append("- Ce n'est pas un avis médical.")
    l.append("- Ce n'est pas une prédiction individuelle.")
    l.append("- L'absence d'expérience dans OpenGenes ne veut pas dire absence de rôle biologique.")
    l.append("")
    l.append("Source : base OpenGenes (longevity-genie/bio-mcp-data), interrogation locale du %s."
             % __import__("datetime").date.today().isoformat())
    return "\n".join(l)


def html(d):
    import html as H

    def ul(items):
        return "".join("<li>%s</li>" % H.escape(str(x)) for x in items)

    blocs = []
    blocs.append("<div class='stat'><b>%d</b><span>expériences de durée de vie</span></div>" % d["n_experiences"])
    blocs.append("<div class='stat'><b>%d</b><span>associations humaines</span></div>" % d["n_associations"])
    blocs.append("<div class='stat'><b>%d</b><span>hallmarks</span></div>" % len(d["hallmarks"]))
    if d["effets"]:
        effets = "".join("<li><b>%s</b> — %d</li>" % (H.escape(k), v) for k, v in d["effets"].items())
    else:
        effets = "<li>Aucune expérience publiée dans OpenGenes</li>"
    pct = "".join("<li><b>%s</b> : %+.1f %%</li>" % (H.escape(o), p) for o, p in d["pct"]) or "<li>—</li>"
    hall = "".join("<li>%s</li>" % H.escape(x) for h in d["hallmarks"] for x in [y.strip().strip("'") for y in str(h).split(",")] if x)
    return """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>GeneProof — {gene}</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{background:#0b0b0d;color:#e8e8ea;font:16px/1.6 system-ui,Segoe UI,sans-serif;margin:0}}
main{{max-width:820px;margin:0 auto;padding:48px 24px}}h1{{font-size:42px;margin:0 0 8px}}
h2{{font-size:20px;margin-top:36px;border-bottom:1px solid #26262b;padding-bottom:8px}}
.sub{{color:#9a9aa4}}.stats{{display:flex;gap:16px;flex-wrap:wrap;margin:28px 0}}
.stat{{background:#131317;border:1px solid #26262b;border-radius:12px;padding:16px 20px;min-width:150px}}
.stat b{{display:block;font-size:30px}}.stat span{{color:#9a9aa4;font-size:13px}}
ul{{padding-left:20px}}li{{margin:4px 0}}.note{{color:#9a9aa4;font-size:13px;margin-top:40px;border-top:1px solid #26262b;padding-top:16px}}
a{{color:#7ee0b8}}</style></head><body><main>
<a href="/genetics/">&larr; Unité de recherche génétique</a>
<h1>GeneProof — {gene}</h1>
<p class="sub">Fiche de preuves publiées. Source : OpenGenes. Pas un avis médical.</p>
<div class="stats">{blocs}</div>
<h2>Effets observés</h2><ul>{effets}</ul>
<h2>Effet moyen sur la durée de vie (expériences positives)</h2><ul>{pct}</ul>
<h2>Hallmarks du vieillissement</h2><ul>{hall}</ul>
<p class="note">Généré le {date}. Les données sont celles d'OpenGenes ; une case vide est une absence
de donnée, pas une absence de rôle biologique.</p>
</main></body></html>""".format(gene=d["gene"], blocs="".join(blocs), effets=effets, pct=pct, hall=hall,
                               date=__import__("datetime").date.today().isoformat())


def principal():
    if DB is None:
        print("base open_genes.sqlite introuvable")
        return 1
    con = sqlite3.connect(DB)
    genes = sys.argv[1:] or GENES
    resume = []
    for gene in genes:
        d = lire_gene(con, gene)
        (SORTIE / (gene + ".md")).write_text(markdown(d), encoding="utf-8")
        (SORTIE / (gene + ".html")).write_text(html(d), encoding="utf-8")
        resume.append(d)
        print("%-8s %-4d exp | %-3d assoc | exp:%s" % (gene, d["n_experiences"], d["n_associations"], d["effets"]))
    (SORTIE / "donnees.json").write_text(json.dumps(resume, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n%d fiches ecrites dans %s" % (len(genes), SORTIE))
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
