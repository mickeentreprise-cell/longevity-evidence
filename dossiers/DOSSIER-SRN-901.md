# DOSSIER SRN-901 / SRN-820 — 2 décembre 2026

> **Ce qui est « du lourd » aujourd'hui : le portefeuille brevets public de Seragon n'est pas
> de la chimie médicinale — c'est de la fabrication de NMN/NR.** Le « modulateur PI3K/Akt/mTOR
> propriétaire » SRN-820 n'a **aucune trace brevetaire publique**. Toute la narration
> « molécule propriétaire » repose sur un composé qui n'est protégé par rien de visible.

---

## 1. La preuve brevets (mesurée en direct, Espacenet + Google Patents)

| Recherche | Résultat |
|---|---|
| Espacenet `txt="SRN-820"` | **Pas de résultat** |
| Espacenet `ti="SRN-820"` | **Pas de résultat** |
| Google Patents `"SRN-820"` / `"SRN820"` | **0 / 0** |
| Espacenet `txt="SRN-901"` | 1 résultat, sans rapport (CN121319087A, iridoïde de *Rhododendron simsii*) |
| Espacenet `pa="seragon"` | **21 résultats**, dont **6 WO récents SERAGON BIOSCIENCES INC** |
| Espacenet `pa="sinopharm seragon"` | 2 WO (JV chinoise) |

### Les 6 brevets SERAGON BIOSCIENCES INC (2024–2025)

| Publication | Date | Objet |
|---|---|---|
| WO2024192935A1 | 2024-09-26 | Mutant de **NADH pyrophosphatase** à performance catalytique améliorée |
| WO2025065843A1 | 2025-04-03 | **Bactérie recombinée pour la production de NMN** |
| WO2025130771A1 | 2025-06-26 | **Sel d'acide organique de nicotinamide ribose**, forme cristalline |
| WO2025152386A1 | 2025-07-24 | Mutant de **NAMPT** (nicotinamide phosphoribosyltransférase) |
| WO2025213622A1 | 2025-10-16 | **Nicotinamide ribokinase** mutante exprimée dans *E. coli* |
| WO2025227530A1 | 2025-11-06 | Mutant de promoteur (expression protéique) |

**Lecture** : 100 % de ces brevets concernent la **production biotechnologique de NMN / NR**
(voie enzymatique, souches, sels cristallins). Aucun ne revendique une molécule de type
inhibiteur PI3K/Akt/mTOR.
Les 15 autres résultats « Seragon » sont l'**ancienne** Seragon Pharmaceuticals (SERD
oncologie, rachetée par Genentech/Roche en 2014).

### Ce que ça implique

1. Seragon **sait breveter** quand la matière est nouvelle (6 WO en 24 mois) : le silence sur
   SRN-820 est donc **informatif**, pas un oubli.
2. Le portefeuille IP sert la **verticalisation sur les ingrédients** (NMN/NR de qualité
   pharmaceutique) — cohérent avec la JV Sinopharm et les produits grand public (RESTORIN,
   Enlivien).
3. Hypothèse renforcée (déjà formulée par Rapamycin News) : **SRN-820 est très probablement
   un composé générique/repositionné** (rapalogue ou inhibiteur connu). La brevetabilité
   repose alors sur la **combinaison + formulation + procédé**, pas sur la molécule.
   → actionnable : demander/inspecter les revendications des 6 WO pour vérifier qu'aucune ne
   couvre une composition à 5 ingrédients (la famille « cocktail » peut être dans un WO non
   encore listé — continuer la veille OPS).

---

## 2. La critique scientifique, chiffres exacts

- **+33 % = durée de vie médiane *restante*** (traitement débuté à 18 mois). En durée **totale** :
  811,5 j → 898,5 j = **+10,7 % (+87 j)**.
- Protocole : 160 souris C57BL/6, 18 mois, régime **TWD** (45 % gras), 500 mg/kg/j, gavage 6 j/7,
  SRN-901 n=44 vs témoin n=44 ; rapamycine/NMN/NR n=24.
- **Aucun groupe d'ablation** : les 4 composants *sans* SRN-820 n'ont jamais été testés →
  **l'effet n'est attribuable à aucun ingrédient**.
- Dans **leur propre** étude, NR et NMN seuls **ne prolongent pas** la médiane — cohérent avec
  la littérature ; la rapamycine, elle, marche modérément.
- Autres données : frailty −70 %, incidence tumorale −30,53 % (communiqué Xinhua/CN).
- Faiblesse éditoriale : Dove Press, **un seul relecteur anonyme**, financé par Seragon,
  6/8 auteurs employés ou actionnaires.

---

## 3. Synergie indépendante : zéro

- Aucune étude indépendante de la combinaison (Europe PMC : 0 hors article Seragon).
- **NR + urolithine A** : 298 références croisées, **aucun essai de co-supplémentation**
  (ClinicalTrials : 66 essais UA, 129 NR, 2 croisements seulement, aucun NR+UA).
- **Quercétine + rapamycine** : 8 titres, modèles de maladie, **aucune donnée de survie**.
- ITP : les revues 2025–26 rappellent l'absence d'additivité systématique et le dimorphisme
  sexuel → un cocktail « +33 % » est l'exception, pas la norme.

---

## 4. La niche (chantier 2) — vérifiée

**Longevity Claw** ([Insilico-org/longeclaw](https://github.com/Insilico-org/longeclaw), package
Cell sept. 2026) : 233 horloges, mapping 12–14 hallmarks, GSEA MSigDB, DrugAge, théorie du
contrôle, découverte de cibles 6D, L-LLM.
→ **Il n'a aucun moteur de perturbation cellulaire** (knockout → Δâge). Le pont
« C2S knockout × hallmarks » est **libre**.

**MVP du pont** (2–3 j après le GPU) :
1. phrases cellulaires de référence : dataset AIDA (`…aida-asian-pbmc-cell-age-related-cell-sentence-balanced-120k`) ;
2. listes de gènes par hallmark : **OpenGenes** (2 403 gènes, 12 catégories) ;
3. knockout 1 gène → nouvelle phrase → `predict_age` → **Δâge** ; médiane par hallmark + IC bootstrap ;
4. **contrôles** : gènes aléatoires, gènes de ménage, gènes absents, ordre des gènes ;
5. sortie open source : classement des hallmarks par impact de perturbation + leaderboard gènes.
Caveat à écrire noir sur blanc : **contre-factuelle interne au modèle**, pas de la biologie.

---

## 5. Les trois chantiers — état et coût

### Chantier 1 — endpoint vLLM vivant (débloque tout)
- Modèle : 27,2 Md paramètres BF16 = **54,5 Go** → **H100 80 Go obligatoire** (pas d'A100 40, pas de MIG).
- Prix : RunPod H100 SXM **≈ 4,39 $/h** facturé à la seconde ; test complet ≈ **1 h ≈ 5–6 $**.
- Commande : `vllm serve transhumanist-already-exists/C2S-Scale-Gemma-2-27B-age-prediction-fullft --dtype bfloat16 --max-model-len 2048 --gpu-memory-utilization 0.92`
- Contrôle de validité : la phrase `MT-CO1 FTL EEF1A1 HLA-B LST1 S100A4` doit donner **≈ 46,0**.
- Pièges : le MCP appelle `/v1/completions` et n'envoie **pas** de clé → pod éphémère, URL privée, suppression immédiate.
- **Blocage restant : compte RunPod + 10 $.** Aucun identifiant présent sur la machine.

### Chantier 2 — le pont
- Prêt à écrire ; ne peut tourner qu'avec le chantier 1.
- Coût GPU du run complet : quelques milliers de requêtes courtes → **< 20 min de H100** (≈ 2 $).

### Chantier 3 — protocole cellulaire (fait ce soir)
→ [`PROTOCOLE-CELLULAIRE-SRN901.md`](PROTOCOLE-CELLULAIRE-SRN901.md)

---

## 6. Fait aujourd'hui, en plus du dossier

- **Deux issues GitHub soumises** avec Chrome (session réelle) :
  - endpoint vLLM : https://github.com/longevity-genie/cell2sentence4longevity-mcp/issues/1
  - bug PDBe : https://github.com/longevity-genie/atomica-mcp/issues/2
- Tour des canaux : 11 connectés / 4 non connectés (Bybit, France Travail, RunPod, Superteam).
- Espacenet : recherches SRN-820/901/Seragon exécutées et archivées dans `_PREUVES/canaux/`.

## 7. Ce qui manque, par ordre

1. **10 $ RunPod + clé API** → je déploie, je teste, je rends l'endpoint (≈ 1 h).
2. **Validation EPO OPS** (réf. 48580) → clés dans `veille_srn\.env` → veille brevets automatique.
3. Puis : pont C2S×hallmarks (2–3 j), protocole cellulaire (3–4 semaines de labo, si labo).

## 8. Limites assumées

Aucun brevet ne prouve l'absence de protection future (délai de 18 mois avant publication PCT).
Le knockout C2S n'est pas une expérience. Le protocole cellulaire est un plan, pas un résultat.
