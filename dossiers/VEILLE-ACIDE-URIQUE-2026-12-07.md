# VEILLE — ACIDE URIQUE, ALLOPURINOL ET LONGÉVITÉ

**Rapport reçu le 7 décembre 2026 ; traité et vérifié le 9 décembre 2026.**
Statut des claims : ✅ vérifié par source directe · ⚠️ plausible mais non retrouvé précisément · ❌ introuvable.

---

## 1. Le rapport reçu (résumé fidèle)

- **Épidémiologie** : NHANES, CHARLS et UK Biobank associeraient hyperuricémie et accélération
  de l'âge biologique de **0,5 à 0,65 an par mg/dL**, seuil critique **4,2 mg/dL**.
- **Mécanisme** : inflammasome **NLRP3** → pyroptose via **gasdermine D (GSDMD)** → boucle avec
  sénescence et **SASP**.
- **Médicaments** : allopurinol (1ʳᵉ ligne), fébuxostat (signal cardiovasculaire **CARES**),
  pégloticase (cas sévères), **darbinurad** (nouvel inhibiteur URAT1, phase 2).
- **Signal anti-âge observationnel** : télomères plus longs sous allopurinol (étude chinoise,
  à confirmer en randomisé).
- **Essais en cours** : **ALL-VASCOR** (phase 3, Pologne, jusqu'en 2028), phase 2 fonction
  diastolique chez Afro-Américains ; **CKD-FIX, PERL, ALL-HEART** négatifs.
- **Revue de décembre 2026** : 17 produits naturels cassant le cycle NLRP3.
- **Tâches demandées** : croisement OpenGenes (NLRP3, IL1B, XDH) ; veille brevets SRN-820 ;
  surveillance des résultats ALL-VASCOR. Surveillance quotidienne 9 h Madrid.

---

## 2. Vérification de chaque claim (mesurée le 9 décembre)

| Claim | Verdict | Preuve mesurée |
|---|---|---|
| **ALL-VASCOR : phase 3, Pologne, jusqu'en 2028** | ✅ **exact** | [NCT05943821](https://clinicaltrials.gov/study/NCT05943821) · sponsor **Poznań University of Medical Sciences** · phase 3 · **n = 1 116** · début 09/2023 · fin primaire et fin d'étude **31/07/2028** · critère principal **MACE** · UA > 5 mg/dL · statut *active, ne recrute plus* · dernière mise à jour **04/12/2026** |
| **Phase 2 fonction diastolique, Afro-Américains** | ✅ **existe** | [NCT05888233](https://clinicaltrials.gov/study/NCT05888233) « Allopurinol Improves Heart Function in African Americans With Resistant Hypertension » · phase 2 · **terminé** |
| **PERL négatif** | ✅ connu | [NCT02017171](https://clinicaltrials.gov/study/NCT02017171) (allopurinol, perte de fonction rénale, diabète de type 1) · terminé 08/2019 |
| **UK Biobank + vieillissement biologique** | ✅ **existe** | « Biological aging and gout risk in hyperuricemia: a UK Biobank cohort study » · *International Journal of Surgery*, févr. 2026, 112(2):3541-3552 · **n = 412 493** |
| **Chiffre 0,5–0,65 an par mg/dL, seuil 4,2** | ⚠️ **non retrouvé tel quel** | direction cohérente avec UK Biobank, mais les valeurs exactes et le seuil ne sont pas confirmés par une source consultée — **à ne pas citer comme établi** |
| **Télomères plus longs sous allopurinol** | ⚠️ **mixte** | une étude de Glasgow ne trouve **pas** de différence significative ; une MR chinoise associe **urate élevé → télomères plus courts** (β = −0,050 ; IC −0,070 à −0,031). Signal directionnel, **pas** de preuve causale |
| **Darbinurad (URAT1) phase 2** | ✅ **existe** | D-0120, **InventisBio** · inhibiteur URAT1 · phase 2 en Chine · [abstract ACR 2026 n°1615](https://acrabstracts.org/abstract/efficacy-and-safety-of-darbinurad-combined-with-allopurinol-in-patients-with-gout-a-randomized-open-label-multiple-dose-phase-ii-study/) : combinaison avec allopurinol, **82,5 % d'atteinte de cible à 12 semaines** |
| **17 produits naturels NLRP3 (revue déc. 2026)** | ⚠️ non vérifié | aucune revue précise identifiée à ce jour |
| **Fébuxostat CARES** | ✅ connu | signal de mortalité cardiovasculaire de l'essai CARES, déjà documenté |

**Conclusion de vérification** : le rapport est globalement **fiable sur les faits vérifiables**
(essais, sponsor, dates, molécule, méta-cohorte). Deux points sont à manier avec prudence :
les **chiffres précis** d'années biologiques par mg/dL, et le **lien causal** télomères–allopurinol.

---

## 3. Croisement OpenGenes (base locale, 1 972 expériences, 247 gènes)

| Gène | Expériences de durée de vie | Hallmarks | Associations humaines | Lecture |
|---|---:|---:|---:|---|
| **NLRP3** | **3** (souris) | 1 (inflammation stérile) | 0 | **Knockout = +18,5 %, +24,6 % et +31,5 % de durée de vie** (DOE : 10.1111/acel.13050 ; 10.1007/s11357-019-00151-6) |
| **IL1B** | 0 | 1 (inflammation stérile) | 1 (juifs ashkénazes, 10.1111/acel.13362) | cible mécaniste, **aucune donnée de survie** |
| **XDH** (xanthine déshydrogénase, enzyme productrice d'acide urique) | **0** | 0 | 0 | **absent de la base** — trou de littérature exploitable |
| PYCARD (ASC) | 0 | 0 | 0 | absent |
| GSDMD (gasdermine D) | 0 | 0 | 0 | absent |
| IL18 | 0 | 1 | 0 | inflammation stérile |
| TNF | 0 | 1 | 1 | inflammation stérile |
| GPX1 | 0 | 1 (ROS) | 1 | stress oxydant |

**Ce que ça dit, sans emballage** : le maillon **NLRP3 est solide** — trois knockouts indépendants
prolongent la vie de souris de 18 à 31 %. Mais **XDH n'a aucune donnée de durée de vie** et
**GSDMD non plus** : la chaîne « acide urique → NLRP3 → GSDMD → pyroptose » est plausible
mécanistiquement, **pas encore validée en survie** dans cette base. C'est exactement le genre
d'écart que nos fiches doivent montrer.

---

## 4. Lien avec notre dossier SRN-901 (nouveau)

Point à ne pas rater : la communication de Seragon sur SRN-901 mentionne une **baisse de
l'acide urique** parmi les marqueurs métaboliques améliorés. Avec la littérature ci-dessus
(acide urique ↔ âge biologique ↔ NLRP3), l'acide urique devient un **candidat de biomarqueur
pont** entre le cocktail et les hallmarks — et un test simple à ajouter au protocole cellulaire.

## 5. Tâches demandées — état

1. **Croisement OpenGenes NLRP3/IL1B/XDH** : ✅ fait (tableau ci-dessus).
2. **Veille brevets SRN-820** : ✅ refaite le 09/12 — `SRN-820` = **0** ; Seragon = **6 WO, inchangé**
   (dernier : WO2025227530A1, 06/11/2025).
3. **Surveillance ALL-VASCOR** : ✅ vérifiée — ACTIVE_NOT_RECRUITING, dernier update 04/12/2026,
   résultat attendu 2028. Surveillance quotidienne programmée à **9 h Madrid** côté DSH.
4. **Site `cryptofuturetech.org/genetics`** : ✅ **HTTP 200** le 09/12 (503 du 7/12 non reproduit ;
   page modifiée entre-temps par une autre session — 39 361 o).

## 6. Prochaines actions proposées

1. **Fiche GeneProof NLRP3** (et IL1B) : données suffisantes — à ajouter à `/genetics/`
   quand le site sera stabilisé (il a bougé le 7–8/12 par une autre session).
2. **XDH** : documenter le trou de littérature comme fiche « 0 expérience » — argument de
   demande de financement (personne n'a testé XDH en survie).
3. **Pont acide urique** : ajouter un marqueur UA au protocole cellulaire (dosage dans le
   milieu) et à la lecture C2S — faisable sans GPU.
4. **H100** : priorité inchangée, **toujours bloquée** : `lambda_api_key.txt` et
   `runpod_api_key.txt` non remplis au 09/12.

---

*Sources : ClinicalTrials.gov API v2 (09/12/2026) ; Europe PMC ; Google Patents ; OpenGenes
local ; International Journal of Surgery 2026 ; ACR 2026 abstract 1615 ; MR chinoise sur
l'urate et les télomères.*
