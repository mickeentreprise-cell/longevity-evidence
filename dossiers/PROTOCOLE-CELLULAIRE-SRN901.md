# PROTOCOLE CELLULAIRE — les 4 composants connus de SRN-901

**Version 1 — 2 décembre 2026.** Objectif : transformer les quatre compléments connus
(nicotinamide riboside, urolithine A, quercétine, acide alpha-lipoïque) en un protocole
**testable**, avec trois lectures : sénescence, autophagie, vieillissement transcriptionnel
(lecture C2S `predict_age`).

---

## 1. Question posée

1. Chaque composant, seul, modifie-t-il la sénescence / l'autophagie / l'âge transcriptionnel ?
2. La combinaison des quatre est-elle **additive ou synergique** (le cœur de la revendication Seragon) ?
3. Quelle part revient à chacun (design d'ablation) — ce que l'article SRN-901 n'a **jamais** testé ?

## 2. Modèles cellulaires

| Modèle | Usage | Pourquoi |
|---|---|---|
| **IMR-90** (fibroblastes pulmonaires humains) ou HDF | sénescence réplicative + stress | référence sénescence, SA-β-gal robuste |
| **PBMC / monocytes CD14+** | âge transcriptionnel C2S | le modèle C2S a été entraîné sur PBMC (AIDA) |
| **HepG2 / Huh7** (option) | stress lipidique | lien avec le régime occidental de l'étude |

## 3. Composés, doses, véhicules

| Composé | Solution stock | Doses testées | Solvant | Note |
|---|---|---|---|---|
| Nicotinamide riboside (NR) | 100 mM dans PBS | **0,5 / 1 / 2 mM** | PBS | dégrade à 37 °C → frais, filtré 0,22 µm |
| Urolithine A | 50 mM DMSO | **10 / 25 / 50 µM** | DMSO ≤ 0,1 % | peu soluble, vérifier absence de précipité |
| Quercétine | 50 mM DMSO | **10 / 25 / 50 µM** | DMSO ≤ 0,1 % | cytotoxique > 50 µM ; fluorescence verte parasite → éviter les lectures GFP |
| Acide alpha-lipoïque | 200 mM DMSO | **100 / 250 / 500 µM** | DMSO ≤ 0,1 % | instable à la lumière → flacons ambrés, frais |
| **Référence mTOR** | rapamycine 10 µM DMSO | **10 / 50 / 100 nM** | DMSO ≤ 0,1 % | contrôle positif autophagie |
| **Contrôle sénescence** | doxorubicine | 0,2 µM / 24 h | eau | induit la sénescence |
| **Contrôle senolytique** | dasatinib 1 µM + quercétine 20 µM | 48 h | DMSO | contrôle positif mort cellulaire sénescente |

⚠️ Les fourchettes sont des **ordres de grandeur de littérature** ; la première expérience est
une **gamme de toxicité** (viabilité 24 h, 72 h) pour fixer les doses définitives. Ne jamais
partir directement sur 7 jours.

## 4. Design expérimental

Facteurs : `composé` × `dose` × `temps`.
- Temps : **24 h**, **72 h**, **7 j** (résultat principal).
- Conditions minimales (n = 3 réplicats biologiques) :

| # | Condition |
|---|---|
| 1 | Véhicule (DMSO/PBS) |
| 2 | NR seul (dose médiane) |
| 3 | Urolithine A seule |
| 4 | Quercétine seule |
| 5 | ALA seul |
| 6 | **Combo 4** (toutes doses médianes) |
| 7–10 | **Ablations** : combo −NR, combo −UA, combo −Q, combo −ALA |
| 11 | Rapamycine (référence) |
| 12 | Rapamycine + combo 4 (option « SRN-820 surrogate ») |
| 13 | Doxorubicine (contrôle sénescence) |

Chaque condition sur une plaque 6/12 puits, essai **indépendant répété 3 fois** (même lot cellulaire).

## 5. Lectures

### Sénescence
- **SA-β-gal** : % de cellules positives (≥ 100 cellules/condition, 2 lecteurs en aveugle).
- qPCR : **CDKN2A (p16), CDKN1A (p21), LMNB1, IL6, IL8, CXCL1, MMP3**.
- Western : p21, p16, LMNB1.
- **γH2AX** : foci par noyau (48 h).

### Autophagie
- Western **LC3B-II / LC3B-I** + **p62/SQSTM1**, à jeun 4 h.
- **Flux** : mesure ± bafilomycine A1 (100 nM, 4 h).
- qPCR : ATG5, ATG7, BECN1, MAP1LC3B.

### Métabolisme / stress
- **MitoSOX** (ROS mitochondriaux), **JC-1** (potentiel membranaire) en option.
- **Seahorse** OCR/ECAR si disponible (mitochondries).
- Viabilité : **resazurine** (gamme de doses).

### Vieillissement transcriptionnel (la lecture C2S)
1. RNA-seq bulk (n = 3/condition), 20–30 M reads PE150.
2. Quantification (STAR/featureCounts ou salmon), TPM par gène.
3. **Conversion en « phrase cellulaire »** : gènes triés par expression décroissante, top 64 à 256
   gènes (même format que l'exemple du modèle : `MT-CO1 FTL EEF1A1 HLA-B …`).
4. `predict_age` (MCP `Cell2Sentence4Longevity`) → **âge prédit par condition**.
5. Sortie : **Δâge** vs véhicule, IC bootstrap ; corrélation avec SA-β-gal et LC3B-II.

> Cette dernière lecture est **impossible sans le chantier 1** (endpoint vLLM vivant).
> Elle est la vraie valeur ajoutée : elle transforme un protocole de biologie cellulaire
> classique en test du modèle C2S.

## 6. Analyse statistique
- Viabilité / SA-β-gal : ANOVA 2 facteurs (composé, dose) + Tukey ; FDR (Benjamini-Hochberg).
- RNA-seq : DESeq2/edgeR, LFC > 1, FDR < 0,05 ; GSEA hallmarks MSigDB + signatures sénescence
  (SenMayo) et autophagie (KEGG hsa04140).
- **Test de synergie** : modèle d'additivité (Bliss ou Loewe) sur la viabilité et sur Δâge.
- Puissance : n = 3 → détecte une différence de 30 % sur SA-β-gal (α 0,05, puissance ~0,8) ;
  pour Δâge, viser n = 4 si le bruit du modèle est élevé.

## 7. Durée, coût, organisation
- 3–4 semaines (1 semaine de mise au point + 2–3 de runs).
- Consommables estimés : **2 000–4 000 €** (sérums, composés, kits SA-β-gal, anticorps, RNA-seq
  ~150–250 €/échantillon × 39 = 6–10 k€ si séquençage inclus).
- Minimum viable sans labo : **sous-traitance CRO** (protocole transférable tel quel).

## 8. Pièges connus (à ne pas répéter)
- Quercétine : interfère avec les lectures de fluorescence et inhibe certains kinases à forte dose.
- NR : dégradation en nicotinamide à 37 °C → préparer extemporanément.
- ALA : photosensible, odeur soufrée, faible solubilité aqueuse.
- Urolithine A : adhère au plastique → pré-incuber les plaques.
- SA-β-gal à pH 6 : ne pas laver trop fort, fixer au bon moment.
- Le « combo 4 » à doses médianes peut être cytotoxique : viabilité obligatoire avant tout.

## 9. Résultats attendus (hypothèses à tester)
- Hypothèse H1 : chaque composant a un effet faible et non significatif ; le combo 4 a un effet
  significatif sur SA-β-gal et LC3B-II.
- Hypothèse H2 : l'ablation qui compte est celle de la **quercétine** (inhibiteur PI3K/Akt
  faible mais documenté) et/ou de l'**urolithine A** (mitophagie).
- Hypothèse H3 : le Δâge C2S ne suit pas les marqueurs classiques (le modèle C2S est entraîné
  sur des PBMC, pas sur des fibroblastes) → c'est un **résultat en soi** à publier.

---

**État** : protocole complet, prêt à exécuter ou à sous-traiter.
Dépendance unique : l'endpoint vLLM (lecture Δâge) ; les autres lectures sont faisables en labo.
