# AUDIT DE COMPLÉTUDE — passe du 9 décembre 2026

**Déclencheur : doute de Micke — « je me demande si tu as bien recherché tout ».** Réponse
honnête : non. Cette passe comble quatre trous et en révèle d'autres.

---

## 1. Ce qui a été ajouté aujourd'hui (mesuré)

### a) Preprints 2026 — le champ bouge chaque semaine
Europe PMC, année 2026 :
- **« partial reprogramming » : 219 publications** (dont : reprogrammation partielle des
  *engram cells* — mémoire —, 8 déc. ; hystérésis épigénétique, 30 nov. ; validation
  transcriptomique de géroprotecteurs sur neurones humains dérivés d'iPSC, 25 nov.).
- **« geroprotector » : 57 publications** (dont : cartographie de connectivité LINCS L1000 pour
  la fragilité, 2 déc. ; hymécromone, évaluation par niveau de preuve, 1 nov. ; obtusifoline,
  criblage virtuel, 4 nov. ; fucoxanthine chez *C. elegans*, 17 juin).
- « longevity supplement » : 3 publications — **aucune ne concerne SRN-901**.
→ Conclusion : il faut une **revue systématique** de ces 219+57 références, pas une lecture
ponctuelle. C'est un chantier à part entière.

### b) HAGR (GenAge + LongevityMap) — enfin téléchargé
Sources : `genomics.senescence.info` → archives `human_genes.zip`, `models_genes.zip`,
`longevity_genes.zip`. Sauvegardées dans `SRN901-DOSSIER/osint/hagr_*.csv`.

| Base | Taille mesurée |
|---|---|
| GenAge humain | **308 gènes** |
| GenAge modèles | **2 206 gènes** |
| LongevityMap | **551 lignes d'associations**, **293 gènes** aussi présents dans OpenGenes |

**Croisement OpenGenes (2 404 gènes) × GenAge humain × LongevityMap :**

| Gène | OpenGenes | GenAge humain | LongevityMap |
|---|---|---|---|
| FOXO3, SIRT1, TP53, MTOR, IGF1R, NFE2L2, TNF | ✅ | ✅ | ✅ |
| **NLRP3** | ✅ | ❌ | ❌ |
| MYC | ✅ | ✅ | ❌ |
| POU5F1, SOX2, KLF4 | ✅ (hallmarks seulement) | ❌ | ❌ |
| **XDH** | ❌ | ❌ | **✅** |
| IL1B | ✅ | ❌ | ✅ |
| NANOG, SOSTDC1, KEAP1 | ❌ | ❌ | ❌ |

**Deux enseignements importants :**
1. **XDH apparaît dans LongevityMap alors qu'il est absent d'OpenGenes** — notre conclusion
   « XDH absent de la littérature » était **trop forte** : il existe des associations humaines.
   À vérifier en détail (quel variant, quelle population, quel niveau de signification).
2. **NLRP3 est présent dans OpenGenes mais absent de GenAge/LongevityMap** : le lien
   NLRP3–longévité repose sur les knockouts souris (3 expériences), pas sur des données
   humaines de longévité. La nuance est importante et doit figurer dans nos synthèses.

### c) Brevets chinois — le portefeuille est aussi déposé en Chine
Recherche `赛诺根` sur Google Patents (8 résultats). Vérifications page par page :
- **CN119709792A** — « Recombinant bacterium for producing NMN… », assigné à
  **赛诺根生物科学有限公司** (Seragon Biosciences Chine), priorité **2023-09-28** — famille du
  WO2025065843A1. ✅ **Seragon confirmé**.
- **CN116286725B** — mutant de NADH pyrophosphatase (brevet **délivré**), page mentionnant
  赛诺根. ✅ **Seragon probable**.
- **CN118931864A** — mutant de NAMPT : mention 赛诺根 absente de la page, assignee non extrait.
  ⚠️ **à confirmer**.
- **CN121319087A** — composé iridoïde anti-âge extrait de *Rhododendron simsii* : **aucune
  mention de Seragon/赛诺根 sur la page** → probablement **pas** un brevet Seragon (apparu dans
  la recherche par similarité de texte). ❌ ne pas l'attribuer à Seragon.

### d) Registres d'essais — accès partiel
| Registre | État mesuré |
|---|---|
| ClinicalTrials.gov | ✅ utilisé (ER-100 : NCT07290244, phase 1, Life Biosciences) |
| EU CTR / CTIS | ❌ **HTTP 403** sur l'API publique |
| jRCT (Japon) | ❌ échec **certificat SSL** |
| ChiCTR (Chine) | ⚠️ réponse compressée/encodée non exploitable → vérification manuelle |

### e) Données SRN-901 — trou confirmé
Toujours **aucune accession** (`GSE`, `E-MTAB`, `PRJNA`, `SRA`) et **aucune section
« Data availability »** dans le texte intégral. Le croisement « données contre données » avec
la reprogrammation est donc **impossible** tant que Seragon ne publie pas ses données.

---

## 2. Ce qui reste à faire (priorisé)

1. **Revue systématique** des 219 + 57 publications 2026 (grille : modèle, intervention, résultat,
   taille, contrôles) — 1 à 2 jours de travail, sans GPU.
2. **XDH dans LongevityMap** : extraire l'association exacte et l'ajouter à la fiche/au dossier.
3. **Vérifier CN118931864A** et chercher d'autres familles CN/JP (CNIPA/J-PlatPat).
4. **Registres** : EU CTR et jRCT en manuel (navigateur), ChiCTR décodé.
5. **Croisement Yamanaka × programme** : prêt (protocole `CROISEMENT-YAMANAKA-2026-12-09.md`),
   bloqué par le GPU (ticket DigitalOcean #13081306).

## 3. Leçon

Le cœur du dossier SRN-901 était solide et croisé. **La périphérie ne l'était pas** : preprints
2026, bases HAGR, brevets chinois, registres non-US. Une recherche n'est pas « complète » parce
que le dossier principal tient — elle l'est quand on a listé ce qu'on n'a pas pu lire.
