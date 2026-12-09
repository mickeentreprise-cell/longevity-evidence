# OSINT EN PROFONDEUR + RECALCUL — SRN-901 / SRN-820 / Seragon

**2 décembre 2026.** Tout ce qui suit est mesuré : texte intégral de l'article (PMC13092247),
Crossref, OpenAlex, Europe PMC, Google Patents, presse chinoise/anglophone. Les estimations
sont marquées comme telles.

---

## 1. Les chiffres exacts, tirés du texte intégral (et non du résumé)

| Groupe | Randomisés | Analysés | Médiane de vie **restante** (IC 95 %) | Effet vs placebo |
|---|---:|---:|---|---|
| **SRN-901** | 44 | **38** | **350,5 j** (309,0–412,0) | **+33,02 %** ; HR 0,54 (0,34–0,85), p<0,01 |
| Placebo | 44 | 42 | 263,5 j (241,0–305,0) | référence, p<0,001 |
| Rapamycine | 24 | 20 | 318,0 j (281,0–399,0) | +20,68 % ; p=0,04 |
| NMN | 24 | 22 | 246,0 j (195,0–278,0) | −6,64 % ; p=0,50 |
| NR | 24 | 16 | 232,0 j (173,0–314,0) | −11,95 % ; p=0,83 |

**Recalcul en durée de vie TOTALE** (traitement débuté à 18 mois ≈ 548 j) :

| Groupe | Médiane totale | % total |
|---|---|---|
| Placebo | 811,5 j | — |
| **SRN-901** | **898,5 j** | **+10,72 % (+87 j)** |
| Rapamycine | 866,0 j | +6,72 % |
| NMN | 794,0 j | −2,16 % |
| NR | 780,0 j | −3,88 % |

- Le « +33 % » est **exact** (350,5/263,5 = +33,02 %), mais c'est la durée **restante**, pas la durée totale.
- **La NR, seul composant NAD⁺ du mélange, tend à diminuer la durée de vie** (−11,95 %, non significatif, n=16).
- Le contrôle interne rapamycine ne fait que **+6,7 % total** (n=20, p=0,04) — l'affirmation de la presse « supérieur à la rapamycine » repose sur ce bras faible.

### Autres chiffres vérifiés
- **Fragilité** : 1,17 (traité) vs 1,57 (contrôle) → **−70 %** de progression (p<0,001). OK.
- **Incidence tumorale** : **13,2 %** chez les traités, réduction **relative de 30,53 %** → contrôle reconstruit = 13,2/(1−0,3053) = **19,0 %**, soit **−5,8 points de pourcentage**. Le « −30 % » est bien relatif, pas absolu.
- **Analyse par sexe** : oui, le papier mentionne des « sex-stratified analyses » (80 mâles + 80 femelles). Point corrigé par rapport à nos notes.
- **Groupe ablation** : absent. Et le papier l'admet lui-même : *« Future work should include factorial or ablation designs that test single agents and defined sub-combinations »*.
- **SRN-820** : **2 mentions dans tout l'article**, aucune structure, aucun poids moléculaire, aucun pourcentage. Impossible à répliquer.
- **Harvard / Mayo** : **0 mention de Harvard, 0 de Mayo** dans le texte de l'article.
- **Financement** : « funded by Seragon ». **6 des 8 auteurs** sont salariés/actionnaires de Seragon (les 2 autres : Tsinghua). Licence **CC BY-NC 3.0** (non commerciale) — alors que le produit est vendu.
- **Taille d'étude** : **160 souris** (80 ♂ + 80 ♀). La presse de Seragon annonce « **plus de 300 souris** » → écart factuel.

---

## 2. Recalcul de dose : ce que 500 mg/kg/jour veut dire chez l'humain

- Souris : 500 mg/kg/j. Conversion HED (facteur 0,081) → **40,5 mg/kg/j** → **2,83 g/j pour 70 kg**.
- Composition : **4 composants équimolaires** (NR, quercétine, ALA, urolithine A) + SRN-820 à
  un « pourcentage interne non divulgué ».
- Répartition calculée (somme des masses molaires des 4 = 991,99 g/mol) :

| Composant (masse molaire) | Si SRN-820 = 5 % | 10 % | 20 % | Repère littérature |
|---|---:|---:|---:|---|
| Nicotinamide riboside (255,25) | 693 mg | 657 mg | 584 mg | 300–1 000 mg |
| Quercétine (302,24) | 821 mg | 777 mg | 691 mg | 500–1 000 mg |
| Acide α-lipoïque (206,33) | 560 mg | 531 mg | 472 mg | 600 mg |
| Urolithine A (228,20) | 620 mg | 587 mg | 522 mg | 500–1 000 mg |
| **SRN-820** | ~142 mg | ~283 mg | ~566 mg | inconnu |

**Conclusion** : les doses humaines équivalentes des 4 composants connus tombent **exactement
dans les doses des compléments courants**. La partie « propriétaire » (SRN-820) représenterait,
selon l'hypothèse, **5 à 20 % de la masse** — le reste est achetable en vrac.

## 3. Coût de réplication vs prix de vente (estimations)

| Poste | Estimation |
|---|---|
| NR 657 mg/j | 0,39 €/j |
| Quercétine 777 mg/j | 0,06 €/j |
| ALA 531 mg/j | 0,03 €/j |
| Urolithine A 587 mg/j | 1,76 €/j |
| **Total 4 composants** | **≈ 2,25 €/j ≈ 67 €/mois** |
| RESTORIN (import Chine) | ~3 000 CNY/mois ≈ **385 €/mois** ; à l'unité : 2 000 CNY+, version « spéciale » > 7 000 CNY |

**Rapport ≈ 5,7×** (produit fini / matières premières), hors SRN-820. Les prix de gros varient :
c'est un ordre de grandeur, pas un devis.

---

## 4. OSINT entreprise

| Élément | Mesuré | Source |
|---|---|---|
| Siège | Irvine, CA | BioPharmGuy, articles |
| Fondation | **2013** (VCBeat) **ou 2016** (BioPharmGuy) — incohérent | [VCBeat](https://www.vcbeathealth.com/article/34382), [BioPharmGuy](https://biopharmguy.com/company.php/Seragon%20Biosciences) |
| Produits | GenomeScore (2020), RESTORIN (PR jan. 2023), Enlivien (2025) | PR [BioSpace 19/01/2023](https://www.biospace.com/seragon-announces-restorin-the-most-advanced-anti-aging-nutraceutical-to-date) |
| JV Chine | Sinopharm International + Seragon → **国药赛诺根**, annoncée au CIIE nov. 2023 ; RESTORIN importé en Chine | VCBeat |
| Claim Harvard / Mayo / Scripps | vient de la **PR de janvier 2023** ; **aucune mention dans l'article** ; aucune preuve de licence publique trouvée à ce jour | PR + article |
| Titre « Files IPO Prospectus » | article VCBeat du 29/06/2024, **le corps ne parle d'aucun dépôt** ; **aucun filing SEC** trouvé (EDGAR full-text : 0 pour « Seragon Biosciences », 0 Form D) | [VCBeat](https://www.vcbeathealth.com/article/34382), SEC EDGAR |
| Brevets | 6 WO, **inventeurs chinois** (龚劲松, 徐国强, 史劲松, 肖慧), priorités 2023-2024, tous **bioprocédé NMN/NR** ; 0 brevet de composition sur SRN-820 | Google Patents (mesuré) |
| 2ᵉ article interne | « Restorin® NR is a Highly Efficient NAD+ Precursor », **DDDT, août 2026**, mêmes auteurs (Weiss, Cao, Liu, Chen, Marshall) | Crossref 10.2147/DDDT.S639156 |
| Citations de l'article SRN-901 | **2** (OpenAlex), 1 (Crossref) — impact quasi nul | OpenAlex/Crossref |
| IF / revue | Dove Press, un seul relecteur anonyme (établi précédemment) | — |
| Phare consommateur | « ~3 000 CNY/mois », « 2 000 CNY+ », « > 7 000 CNY version spéciale » ; débat public « impôt sur les riches ? » | [Sina/界面 jan. 2026](https://finance.sina.com.cn/jjxw/2026-01-22/doc-inhietyt5699615.shtml) |
| FDA / litiges / warning letters | **rien trouvé** à ce stade (à re-vérifier) | — |

---

## 5. Ce que le recalcul change dans notre conclusion

1. **Le résultat principal tient** : +33 % restant, HR 0,54, fragilité −70 %, tumeurs −30 % relatif. Ce n'est pas inventé.
2. **Mais l'effet total est +10,7 %**, et le contrôle interne le plus proche (rapamycine) fait +6,7 % avec n=20.
3. **La NR seule, dans leur propre étude, tend à réduire la durée de vie** (−12 %, ns) — ce qui affaiblit l'idée que le mélange agit par la voie NAD⁺.
4. **L'attribution est impossible** — et le papier le reconnaît explicitement. Le groupe « 4 composants sans SRN-820 » n'existe pas.
5. **La molécule propriétaire reste invisible** : 2 mentions, zéro structure, zéro brevet, zéro pourcentage. Et le portefeuille IP public est **de la fermentation NMN/NR** (inventeurs chinois, PCT chinois).
6. **Deux affirmations marketing ne tiennent pas** : « plus de 300 souris » (le papier en a 160) et « IPO prospectus » (aucun dépôt SEC identifié).
7. **Économiquement** : les doses humaines équivalentes sont des doses de compléments standard, ≈ 67 €/mois de matières premières contre ≈ 385 €/mois pour le produit importé.

---

## 6. À vérifier ensuite (liste courte, dans l'ordre)

1. Registre **Californie** (bizfileonline, 429 pour l'instant) : entité exacte, date, dirigeants.
2. **Harvard OTD / Mayo Ventures / Scripps** : existe-t-il une licence publique ? (le claim vient d'une PR, pas du papier).
3. **IPO** : Hong Kong (HKEX) ou Chine (A-share) ? Le titre VCBeat de 2024 parle d'un prospectus — chercher HKEX/A-share, pas seulement SEC.
4. **CN119709792A** (brevet chinois repéré) : assignée à qui ? lien avec Seragon ?
5. Veille **FDA warning letters / FTC / plaintes** sur RESTORIN et Enlivien.
6. Lire le **2ᵉ article** (Restorin NR, août 2026) : mêmes faiblesses de méthode ? financement ?

---

## 7. Fichiers de preuve

- Texte intégral : `SRN901-DOSSIER/osint/article-fulltext.xml` / `.txt` (PMC13092247)
- Métadonnées : `osint/openalex-work.json`, `osint/europepmc-article.json`
- Brevets : `osint/brevets-seragon.json`
- Presse : liens ci-dessus (VCBeat, BioSpace, Sina).
