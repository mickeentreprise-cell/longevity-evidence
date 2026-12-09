# REPROGRAMMATION PARTIELLE / YAMANAKA — note de recherche

**9 décembre 2026.** Pourquoi ce champ entre dans le programme, ce que les données disent,
et ce qu'on en fait concrètement.

---

## 1. Le point de départ

Les **facteurs Yamanaka** — OSKM : **POU5F1** (Oct4), **SOX2**, **KLF4**, **c-MYC** (Nobel 2012) —
reprogramment une cellule différenciée en cellule souche pluripotente. Depuis 2016, la
**reprogrammation partielle** (expression cyclique, sans pluripotence complète) réjuvénile des
tissus chez la souris : vision (Lu et al. 2020), progeria (Ocampo et al. 2016), épigénome
(Sinclair et al. 2020), reins, cœur. Le champ est massivement financé (Altos Labs, ~3 Md$).

**État clinique : préclinique.** Aucun essai humain validé, aucun produit. Risques connus :
tératomes, cancer (c-Myc est un oncogène), perte d'identité cellulaire.

## 2. Ce que dit notre base (OpenGenes, mesuré le 9 décembre)

| Gène | Expériences de durée de vie | Hallmarks | Critères | Lecture |
|---|---:|---:|---:|---|
| **POU5F1** (Oct4) | **0** | 1 | 2 | cible de reprogrammation, **aucune donnée de survie** |
| **SOX2** | **0** | 1 | 1 | idem |
| **KLF4** | **0** | 1 | 1 | idem |
| **MYC** | **5** | 1 | 4 | **knockout = +10,7 %, +15,1 %, +20,9 % de durée de vie** (souris, *Cell* 2015, DOI 10.1016/j.cell.2014.12.016) |
| **NANOG** | 0 | 0 | 0 | absent |
| **LIN28A / LIN28B** | 0 | 0 | 0 | absents |
| SALL4, UTF1, DPPA3/5, ZFP42 | 0 | 0 | 0 | absents |

Et aucun hallmark ni critère d'OpenGenes ne contient le mot « reprogramming ».

## 3. Le paradoxe, qui est tout l'intérêt

- Pour **reprogrammer**, on **surexprime c-Myc**.
- Pour **vivre plus longtemps**, les données OpenGenes disent qu'il faut **baisser c-Myc**
  (knockout : +10,7 à +20,9 % de durée de vie).
- Autrement dit : le facteur qui réjuvénile in vitro est aussi un gène dont la réduction
  prolonge la vie chez la souris. Toute stratégie « reprogrammation » doit résoudre ce conflit —
  c'est exactement ce qu'une fiche de preuves doit montrer, sans le masquer.

## 4. Pourquoi ça entre dans le programme maintenant

### a) Série de fiches GeneProof « reprogrammation partielle »
Six fiches publiées avec la série : **MYC, POU5F1, SOX2, KLF4, NANOG, LIN28A**. Elles montrent
noir sur blanc : 0 expérience de survie pour OSK, 5 pour MYC, et le sens de l'effet.

### b) Le contrôle positif du pont C2S (le plus important)
Notre pont in silico doit être validé avant publication. Le test le plus propre :
1. choisir des **transcriptomes publiés de reprogrammation partielle** (données publiques, GEO) ;
2. les passer dans **Cell2Sentence** et calculer le Δâge prédit ;
3. **attendu : Δâge négatif** (rajeunissement) sur les échantillons reprogrammés vs contrôles ;
4. contrôles négatifs : gènes aléatoires, tissus non reprogrammés, ordre des gènes.
Si le modèle détecte ce rajeunissement connu, le pont a une validation externe crédible.
Si le modèle ne le détecte pas, c'est un résultat négatif à publier — et une limite majeure
du modèle, qu'il faut connaître avant de l'utiliser pour autre chose.

### c) Ce qu'on ne fait pas
- Aucun essai humain, aucune auto-expérimentation.
- Aucun mélange avec SRN-901 (aucun rapport scientifique ni commercial).
- Aucune promesse : la reprogrammation partielle reste **préclinique**.

## 5. Prochaines étapes

1. ✅ Six fiches publiées + dossier (ce document).
2. ⬜ Sélectionner 2–3 jeux de données publics de reprogrammation partielle (GEO) et préparer
   la pipeline de phrases cellulaires.
3. ⬜ Dès que le GPU est autorisé (ticket DigitalOcean #13081306) : exécuter le contrôle positif
   + le pont knockout × hallmarks, et publier les deux résultats.

---

*Sources : OpenGenes local (1 972 expériences) ; Cell 2015 DOI 10.1016/j.cell.2014.12.016 ;
Ocampo et al. 2016, Lu et al. 2020, Sinclair et al. 2020 (reprogrammation partielle, préclinique).*
