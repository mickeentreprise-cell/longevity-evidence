# CROISEMENT YAMANAKA × NOTRE PROGRAMME — plan, limites, ce qui est possible

**9 décembre 2026.** Réponse à la critique : « si les recherches Yamanaka ne sont pas croisées
avec les nôtres, ça sert à quoi ? » — Voici le croisement, ce qui le bloque, et ce qu'on peut
faire sans GPU.

---

## 1. Constat dur : le croisement « données contre données » est impossible

**Seragon n'a pas déposé les données omiques de SRN-901.** J'ai cherché dans le texte intégral
(73 786 caractères) toute mention d'accession : `GSE`, `E-MTAB`, `PRJNA`, `SRA`, section
« Data availability » → **aucune**. Le papier décrit un RNA-seq, un métabolome et un protéome,
mais **ne publie ni les données brutes, ni les matrices traitées**.

Conséquence directe : on **ne peut pas** croiser le transcriptome SRN-901 avec les
transcriptomes de reprogrammation partielle. Le croisement devra se faire à deux autres niveaux.

## 2. Les trois croisements possibles (par ordre de faisabilité)

### Croisement A — Signatures de gènes (faisable sans GPU, maintenant)
- D'un côté : les gènes rapportés par SRN-901 dans la communication (Sirt6, Parp1, Sod2 **en
  hausse > 70 %** ; Igf1r, Ccl4, IL6 **en baisse > 40 %**) — chiffres de communiqué, à traiter
  comme tels.
- De l'autre : les signatures publiées de reprogrammation partielle (OSK/OSKM) : gènes
  surexprimés/sous-exprimés dans les études Ocampo 2016, Lu 2020, Sinclair 2020.
- Mesure : recouvrement de signatures (Jaccard, hypergéométrie sur les listes), direction
  concordante ou opposée.
- **Ce que ça peut donner** : « le profil revendiqué par SRN-901 ressemble-t-il (ou pas) à une
  signature de reprogrammation ? » — première réponse factuelle à ta question.
- **Limite** : communiqué ≠ données ; résultats indicatifs, pas démonstratifs.

### Croisement B — Validation du pont C2S sur des transcriptomes de reprogrammation (GPU)
- Données publiques de reprogrammation partielle (Altos 2026 : **ENA PRJNA1263275**, vérifié ;
  Ocampo 2016 / Lu 2020 : jeux GEO à identifier proprement — les premières requêtes automatiques
  n'ont pas abouti, à refaire à la main).
- Passer les échantillons reprogrammés + contrôles dans **Cell2Sentence** → Δâge prédit.
- **Attendu** : Δâge négatif (rajeunissement) sur les échantillons reprogrammés.
- Si oui : le pont a une **validation externe** sur un phénomène connu. Si non : limite majeure
  du modèle à publier.
- **Contrôles** : gènes aléatoires, tissus non reprogrammés, ordre des gènes, répétitions.

### Croisement C — Matrice de knockouts OSKM / MYC (GPU)
- Notre base OpenGenes donne les priors : **MYC knockout = +10,7 à +20,9 % de durée de vie**
  chez la souris ; OSK = **0 donnée**.
- Expérience C2S : knockout de MYC seul, panel OSK (sans c-Myc), OSK + c-Myc, vs contrôles →
  Δâge prédit et classement par hallmark.
- **Question posée** : le modèle « voit-il » le paradoxe c-Myc (réduction = rajeunissement
  transcriptionnel, surexpression = reprogrammation) ?

## 3. Pourquoi la demande DigitalOcean n'est pas « fausse » — mais elle doit être priorisée

- La demande (#13081306) porte sur un **quota GPU**, pas sur une hypothèse scientifique : elle
  reste valable.
- En revanche, l'ordre d'utilisation du GPU change : **le premier calcul ne sera pas un knockout
  au hasard, ce sera le croisement B (validation du pont sur la reprogrammation)** — un test
  avec hypothèse pré-enregistrée, contrôles et résultat publié quoi qu'il arrive.
- Tant que le quota est refusé : je peux faire le **croisement A** (signatures, sans GPU) et
  préparer/figer le protocole B (jeux de données, hypothèses, contrôles).

## 4. Ce qui change dans le dossier SRN-901

Ajout d'un point de critique vérifiable : **absence de section « Data availability » et
d'accessions** dans le texte intégral → **non reproductible** en l'état. C'est un argument
factuel, pas une opinion, et il rejoint les autres écarts déjà documentés (« 300+ souris » vs
160, aucun groupe d'ablation, SRN-820 non divulgué).

## 5. Prochaines actions

1. ⬜ Croisement A : construire les listes SRN-901 (communiqué) et reprogrammation (littérature),
   calculer le recouvrement, publier le tableau. **Sans GPU.**
2. ⬜ Identifier les jeux GEO/ENA exacts pour B (Ocampo, Lu, Sinclair, Altos) et figer le protocole.
3. ⬜ Dès le quota GPU : exécuter B, puis C, publier positif **et** négatif.

---

*Sources vérifiées : texte intégral SRN-901 (aucune accession) ; ClinicalTrials.gov
NCT07290244 (ER-100, Life Biosciences, phase 1) ; ENA PRJNA1263275 (Altos Labs, 2026) ;
OpenGenes local (MYC 5 expériences, KO +10,7/+15,1/+20,9 %).*
