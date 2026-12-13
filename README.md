# Cartographie automatique des alertes vers MITRE ATT&CK

Projet académique visant à étudier la cartographie automatique de textes de cybersécurité vers les techniques et tactiques MITRE ATT&CK Enterprise.

## Objectif

Classer des descriptions CTI et des alertes de type SIEM en :
- techniques MITRE ATT&CK (529 classes) ;
- tactiques MITRE ATT&CK (14 classes).

## Méthodologie

- Dataset de développement : `sarahwei/cyber_MITRE_CTI_dataset_v15` (Hugging Face).
- Dataset préparé : 12 999 exemples.
- Séparation par groupes : 9 008 entraînement, 1 976 validation et 2 015 test.
- Modèle principal : `bert-base-uncased`, longueur maximale 256 tokens.
- Prédiction des techniques : Weighted CrossEntropy avec logit adjustment (alpha = 0,63).
- Prédiction des tactiques : Baseline BCE.
- L'application utilise deux checkpoints BERT entraînés séparément, et non un seul modèle partagé avec deux têtes.
- Une expérience comparative indépendante, Phase 3B, étudie une formulation multi-label des techniques avec `BCEWithLogitsLoss`. Elle ne remplace pas le modèle principal et n'est pas utilisée dans la démonstration Phase 5.

## Résultats rapportés

### Évaluation sur le jeu de test (in-distribution)

Les résultats ci-dessous correspondent à l'évaluation initiale du modèle principal sur la partition de test de 2 015 lignes.

| Cible | Métrique | Résultat |
|---|---|---:|
| Techniques | Top-1 accuracy | 47,59 % |
| Techniques | Top-5 accuracy | 68,34 % |
| Techniques | Macro-F1 (298 classes éligibles) | 17,45 % |
| Tactiques | Micro-F1 | 83,36 % |

### Comparaison contrôlée — Phase 3 baseline vs Phase 3B

Une évaluation complémentaire a été réalisée sur les mêmes **2 005 groupes de test**, avec le même vocabulaire de **529 techniques** et la même matrice de labels de référence. Cette comparaison est distincte des résultats initiaux ci-dessus (2 015 lignes non regroupées).

| Métrique de classement | Phase 3 baseline | Phase 3B multi-label |
|---|---:|---:|
| Recall@1 | **12,29 %** | 11,02 % |
| Recall@3 | **25,31 %** | 19,70 % |
| Recall@5 | **34,96 %** | 22,57 % |
| Recall@10 | **42,59 %** | 29,23 % |
| Hit@1 | **12,32 %** | 11,02 % |
| Hit@3 | **25,34 %** | 19,70 % |
| Hit@5 | **35,01 %** | 22,59 % |
| Hit@10 | **42,64 %** | 29,28 % |

Sur cette comparaison contrôlée, le modèle Phase 3 baseline obtient de meilleurs résultats sur toutes les métriques de classement rapportées. La Phase 3B reste une expérience comparative et n'est pas promue comme modèle principal.

**Précaution d'interprétation :** les métriques de classement ci-dessus sont calculées de façon identique pour les deux modèles. En revanche, les métriques F1 avec seuil de Phase 3B (seuil 0,40) et les métriques Top-1 du baseline reposent sur des politiques de prédiction différentes ; elles ne constituent donc pas une comparaison directe de règles de décision identiques. Les détails et les autres métriques de Phase 3B sont disponibles dans [la documentation de l'expérience Phase 3B](docs/phase3b_multilabel_experiment.md).

### Évaluation OOD — alertes SIEM synthétiques

L'évaluation Phase 4 utilise 50 alertes synthétiques. Elle constitue une expérience exploratoire de changement de domaine et de style, et non une validation sur des journaux SIEM réels.

| Cible | Métrique | Résultat |
|---|---|---:|
| Techniques | Top-1 accuracy | 12 % |
| Techniques | Top-5 accuracy | 36 % |
| Techniques | Macro-F1 | 6,34 % |
| Tactiques | Micro-F1 | 55,05 % |
| Tactiques | Macro-F1 | 34,15 % |
| Tactiques | Subset accuracy | 38 % |
| Tactiques | Hamming loss | 7 % |
| Tactiques | Macro Average Precision (12 classes avec positifs) | 61,93 % |
| Tactiques | Macro Average Precision (14 classes, dont 2 sans positifs) | 53,08 % |

**Clarification de la Macro Average Precision :** les deux valeurs sont cohérentes et correspondent à deux conventions de moyenne. Le notebook calcule la moyenne sur les 14 tactiques ; les deux classes sans exemple positif contribuent avec une AP nulle, ce qui donne 53,08 %. Le fichier de synthèse calcule la moyenne uniquement sur les 12 tactiques ayant au moins un exemple positif, ce qui donne 61,93 %. Les deux valeurs sont documentées dans le tableau avec leur périmètre. Cela ne remplace pas la reproduction indépendante de l'ensemble des expériences.

## Structure du dépôt

- `notebooks/` : notebooks des phases 2, 3, 4 et 5, avec leurs statuts précisés dans `notebooks/README.md`. Le notebook de démonstration utilise le seuil tactique 0,32 sélectionné sur validation ; l'évaluation OOD Phase 4 conserve 0,50.
- `data/phase4/` : alertes synthétiques, prédictions et résultats de l'évaluation OOD.
- `docs/` : méthodologie, synthèse des résultats, [audit technique initial](docs/audit_technique_initial.md), [plan de présentation](docs/presentation_technique.md), [comparaison Phase 3B](docs/phase3b_multilabel_experiment.md) et prompts de revue indépendante [Claude](docs/claude_audit_prompt.md) / [Manus](docs/manus_audit_prompt.md).
- `configs/` : configuration d'exemple sans secrets.
- `src/` : emplacement prévu pour le code source réutilisable ; aucun module applicatif n'y est encore implémenté.
- `tests/` : tests de cohérence des artefacts CSV de la Phase 4.

Les datasets complets et les checkpoints du modèle ne sont pas inclus dans le dépôt.

## Limites

- Le jeu OOD comprend seulement 50 alertes synthétiques.
- Les données d'entraînement sont de type question-réponse CTI et diffèrent du format des alertes SIEM.
- Les résultats OOD ne doivent pas être généralisés aux environnements SOC réels.
- Les scores du modèle ne sont pas des probabilités de confiance calibrées.
- Les métriques rapportées doivent encore faire l'objet d'une reproduction indépendante à partir des artefacts expérimentaux originaux.
- La démonstration Phase 5 corrigée a été réexécutée dans Google Colab le 11/12/2026 : chargement des deux checkpoints, exécution complète du notebook, lancement de l'interface Gradio et deux tests fonctionnels manuels. Le message de seuil affiche désormais correctement 0,32. Ces tests vérifient le fonctionnement de la démonstration, pas la justesse sémantique des prédictions ni la reproductibilité indépendante dans un environnement vierge. Le détail est consigné dans `docs/phase5_functional_tests.md`.

## Vérification locale

Depuis la racine du dépôt, exécuter les contrôles de cohérence des artefacts Phase 4 :

```bash
python -m unittest discover -s tests -v
```

Ces tests vérifient les CSV et les métriques recalculables à partir des prédictions sauvegardées ; ils ne relancent pas l'inférence ni l'entraînement.

## Reproductibilité et sécurité

Avant toute publication finale :
- documenter les versions exactes des dépendances ;
- vérifier la provenance et les licences des données ;
- reproduire les métriques depuis les prédictions et artefacts originaux ;
- exécuter les tests ajoutés et effectuer un test complet dans un environnement vierge ;
- ne jamais publier de checkpoints, identifiants, clés API, tokens ou données personnelles.

## Statut

Les notebooks et les artefacts documentaires des phases 2 à 5 sont présents dans le dépôt. Le notebook canonique Phase 5 a été nettoyé et sa version corrigée a été réexécutée avec succès dans Google Colab le 11/12/2026 ; deux tests fonctionnels manuels sont documentés dans `docs/phase5_functional_tests.md`. La comparaison contrôlée Phase 3 / Phase 3B sur 2 005 groupes de test favorise le modèle baseline pour le classement des techniques ; Phase 3B est conservée comme expérience comparative. L'écart apparent de Macro Average Precision Phase 4 est expliqué par deux périmètres de moyenne et les contrôles de cohérence des artefacts Phase 4 sont disponibles dans `tests/`. La reproduction indépendante de l'ensemble des expériences et l'implémentation des modules applicatifs restent à réaliser.
