# CALCUL GRATUIT OU UNIVERSITAIRE — options réelles pour notre programme

**9 décembre 2026.** Objectif : faire tourner le modèle 27B (54,5 Go en BF16, donc **80 Go de
VRAM minimum**) sans payer, ou en payant uniquement ce qui est nécessaire.

Constat dur : **aucun programme gratuit sérieux ne donne 80 Go de GPU à un particulier sans
affiliation ou sans carte**. Voici les chemins, triés par réalisme.

---

## 1. Les programmes gratuits qui existent vraiment

| Programme | Ce qu'il donne | Carte requise ? | Fit pour nous | Statut |
|---|---|---|---|---|
| **Hugging Face — Community GPU Grants** (ZeroGPU Spaces) | Espaces GPU (H200 découpés) pour démos de recherche ouvertes ; comptes gratuits = 2 Spaces ZeroGPU, grant au-delà | **Non** (compte HF gratuit) | 4-bit 27B plausible (~16 Go) ; pas de serveur vLLM persistant ; quota quotidien ; mise en place lourde | ⬜ à tenter |
| **Google TPU Research Cloud (TRC)** | Quota TPU gratuit pour recherche ML ouverte ; candidature ouverte à « anyone » | Projet Google Cloud (à vérifier) | **TPU**, pas adapté à vLLM/CUDA ; utile si on porte le modèle sur JAX | ⬜ secondaire |
| **Kaggle Notebooks** | 30 h/semaine de T4 ×2 ou P100 (16 Go) | Non | BF16 impossible ; 4-bit en GGUF split possible mais lent et fragile | ⬜ secours |
| **Google Colab (gratuit)** | T4 16 Go | Non | 27B 4-bit très limite ; lent | ❌ |
| **Modal (Starter)** | **30 $/mois de crédit** (H100 80 Go, A100) | **Oui** (moyen de paiement) | Excellent en théorie : H100 ~3,9 $/h → ~7 h/mois gratuites | ❌ bloqué par la carte |
| **Beam** | **30 $/mois de crédit** renouvelé, H100 | Oui (à confirmer) | Même logique que Modal | ❌ bloqué par la carte |
| **Lightning AI** | crédits GPU mensuels limités | Oui (à confirmer) | L4/A10 insuffisant pour BF16 | ❌ |

**Conclusion** : sans carte, le seul vrai candidat est **Hugging Face ZeroGPU** (4-bit, quota,
mais zéro euro). Avec carte, **Modal/Beam** donnent 30 $/mois — mais la carte est justement le
blocage actuel.

---

## 2. La voie universitaire — la seule qui donne 80 Go gratuits

Les clusters académiques ne vendent pas de GPU : ils donnent des **comptes à des chercheurs
affiliés** (université, institut, parfois entreprise partenaire). Accès typiques :

| Institution | Cluster / accès | Condition d'éligibilité |
|---|---|---|
| Université de Genève | cluster **Baobab** | membre UNIGE ou collaboration formalisée |
| EPFL | **SCITAS** | affiliation EPFL requise |
| ETH Zurich | **Euler** | affiliation ETH requise |
| UNIL / UniBE / HES-SO | clusters locaux | affiliation ou partenariat |
| **CSCS** (Lugano) | supercalculateur national | allocation sur dossier, institution suisse reconnue |
| EuroHPC / PRACE | accès compétitif | PI dans une institution européenne |

**Le chemin réaliste pour nous** : une **collaboration de recherche** avec un laboratoire
(« chercheur associé », « collaboration externe », co-signature d'un preprint). Le laboratoire
met quelques heures de GPU ; nous apportons l'analyse, les outils open source et la publication.

Cibles cohérentes avec notre sujet (vieillissement, bio-informatique, longévité) :
labs de génétique du vieillissement à **UNIGE / EPFL / UNIL / ETH**, plateformes de
bio-informatique suisses (**SIB**), et groupes qui utilisent déjà OpenGenes ou des horloges
transcriptomiques. Il faut une lettre courte + le dossier vérifiable déjà écrit
([DOSSIER-RECHERCHE-OUVERTE.md](DOSSIER-RECHERCHE-OUVERTE.md)).

**Texte à envoyer (FR, prêt) :**

> Objet : collaboration de calcul pour un programme ouvert de vérification des promesses de longévité
>
> Madame, Monsieur,
> Je développe un programme indépendant qui vérifie publiquement les affirmations des produits de
> longévité. Ce qui est déjà publié est vérifiable : analyse des 6 brevets de Seragon Biosciences
> (aucun ne porte sur leur molécule vedette), recalcul intégral de l'étude SRN-901, 8 fiches de
> preuves sourcées (OpenGenes), 3 serveurs MCP open source.
> Il me manque quelques heures de GPU 80 Go pour tester un modèle de prédiction d'âge
> transcriptionnel (27 milliards de paramètres, 54,5 Go) et publier un pont contrôlé entre
> perturbation cellulaire et hallmarks du vieillissement — avec contrôles aléatoires et publication
> des résultats négatifs.
> Je propose une collaboration : accès ponctuel à votre cluster en échange de l'analyse complète,
> du code open source et de la co-signature. Toutes les sorties seraient ouvertes.
> Je peux fournir le dossier complet et les références sous 24 h.
> [signature]

**Version courte EN** : « *Open verification program for longevity claims — 6 patents analysed,
full-text SRN-901 recalculation, 8 sourced evidence sheets, 3 open MCP servers. I request a few
GPU-hours (80 GB) to test a 27B transcriptional-age model and publish a controlled
knockout-to-hallmark bridge, with negative results included. Open outputs, co-authorship welcome.* »

---

## 3. Le compromis immédiat : 4,41 $ avec PayPal

**DigitalOcean GPU Droplet H100 80 Go, PayPal accepté**, ≈ **4,41 $/h**. Une heure suffit pour
le test complet (`predict_age` + contrôle ≈ 46,0). C'est ce qu'il y a de plus rapide si le
compte PayPal fonctionne : **~4,50 $ pour un résultat publié**, sans engagement ni carte.

## 4. Plan recommandé

1. **Maintenant** : DigitalOcean + PayPal (~4,50 $) → premier test réel et publié.
2. **En parallèle** : envoyer la lettre de collaboration à 3–5 laboratoires (gratuit, 30 min) ;
   si un labo répond, on obtient des heures de cluster pour la suite (campagne complète, pas
   seulement un test).
3. **Option zéro-euro** : tenter Hugging Face ZeroGPU (4-bit) — je peux préparer la Space, mais
   il faudra un compte HF et un token, et le résultat sera moins fidèle qu'en BF16.
4. **Ne pas compter** sur Colab/Kaggle pour le BF16 : trop petits.

---

*Sources : modal.com/pricing (30 $/mois Starter, moyen de paiement requis) ; beam.cloud ($30/mois) ;
sites.research.google/trc (candidature ouverte) ; docs Hugging Face Spaces (Community GPU Grants,
ZeroGPU) ; DigitalOcean GPU Droplets (PayPal accepté, H100 80 Go ≈ 4,41 $/h).
Éligibilités universitaires à confirmer auprès des institutions.*
