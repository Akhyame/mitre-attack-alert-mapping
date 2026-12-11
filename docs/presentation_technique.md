# Plan de présentation technique
## Projet : Cartographie automatique des alertes vers MITRE ATT&CK

Durée indicative : 10 à 12 minutes, suivies des questions.

## Diapositive 1 — Contexte et problématique
- Les équipes de sécurité analysent des descriptions d'incidents, des rapports CTI et des alertes.
- Relier manuellement ces textes aux techniques et tactiques MITRE ATT&CK demande du temps et une expertise.
- Question du projet : dans quelle mesure un modèle NLP peut-il assister cette cartographie ?

**À dire :** le système est une aide à l'analyse ; il ne remplace pas la validation d'un analyste.

## Diapositive 2 — Objectifs
- Construire un pipeline de classification de textes de cybersécurité.
- Prédire les techniques MITRE ATT&CK parmi 529 classes.
- Prédire les tactiques parmi 14 classes.
- Étudier le comportement sur des données proches de l'entraînement puis sur des alertes SIEM synthétiques.

## Diapositive 3 — Données et préparation (Phase 2)
- Source : `sarahwei/cyber_MITRE_CTI_dataset_v15`.
- 12 999 exemples initiaux.
- Partition par groupes : 9 008 entraînement, 1 976 validation, 2 015 test.
- 529 techniques et 14 tactiques.
- Contrôle des groupes normalisés pour limiter les fuites entre partitions.

**Visuel conseillé :** diagramme du pipeline de préparation et répartition train/validation/test.

## Diapositive 4 — Architecture et stratégie de modélisation (Phase 3)
- Backbone : `bert-base-uncased`, longueur maximale de 256 tokens.
- Deux modèles BERT entraînés séparément :
  - techniques : Weighted CrossEntropy avec logit adjustment, alpha = 0,63 ;
  - tactiques : baseline BCE multi-label.
- Les deux sorties sont exploitées par l'application de démonstration.

**Point à préciser :** il ne s'agit pas d'un unique BERT partagé avec deux têtes multi-tâches.

## Diapositive 5 — Résultats sur le test (in-distribution)
| Cible | Mesure | Résultat |
|---|---|---:|
| Techniques | Top-1 accuracy | 47,59 % |
| Techniques | Top-5 accuracy | 68,34 % |
| Techniques | Macro-F1 (298 classes éligibles) | 17,45 % |
| Tactiques | Micro-F1 | 83,36 % |

**Interprétation :** la prédiction des tactiques est plus stable ; la classification fine des techniques reste difficile, notamment avec le déséquilibre des classes.

## Diapositive 6 — Évaluation OOD (Phase 4)
- 50 alertes SIEM synthétiques, distinctes du style CTI question-réponse utilisé à l'entraînement.
- Techniques : Top-1 12 %, Top-5 36 %, Macro-F1 6,34 %.
- Tactiques : Micro-F1 55,05 %, Macro-F1 34,15 %, subset accuracy 38 %, Hamming loss 7 %.
- Cette expérience indique une baisse de performance lors du changement de domaine.

**Précaution :** 50 alertes synthétiques ne permettent pas de conclure sur la performance dans un SOC réel.

## Diapositive 7 — Application de démonstration (Phase 5)
- Notebook canonique : `notebooks/05_Phase5_Demo_Application.ipynb`.
- Chargement des deux checkpoints et reconstruction des priors de techniques depuis les données d'entraînement.
- Vérification des dimensions : 529 scores de techniques et 14 scores de tactiques.
- Interface Gradio permettant de saisir une alerte et d'afficher les prédictions.

**Démo live :** saisir une alerte courte, afficher le Top-5 des techniques et les tactiques prédites, puis expliquer qu'il s'agit de scores du modèle.

## Diapositive 8 — Vérification et qualité du dépôt
- Tests de cohérence des artefacts Phase 4 disponibles dans `tests/`.
- Notebook Phase 5 exécuté dans Google Colab le 11/12/2026.
- Les deux checkpoints ont été chargés ; les sorties et l'interface Gradio ont été vérifiées.
- Cette vérification dans une session Colab n'est pas une reproduction indépendante dans un environnement vierge.

## Diapositive 9 — Limites
- Données d'entraînement CTI Q&A, alors que l'application vise aussi des alertes SIEM.
- Évaluation OOD limitée à 50 exemples synthétiques.
- Déséquilibre important entre techniques.
- Les scores ne sont pas des probabilités de confiance calibrées.
- Reproduction indépendante et validation sur des alertes réelles nécessaires.

## Diapositive 10 — Conclusion et perspectives
- Le projet démontre un pipeline de cartographie automatique de textes vers MITRE ATT&CK.
- Les résultats sont encourageants sur les tactiques en test interne, mais la généralisation aux alertes SIEM reste limitée.
- Perspectives : enrichir les données SIEM réelles et annotées, améliorer la robustesse OOD, calibrer les scores, analyser les erreurs et intégrer une validation humaine.

## Questions probables du jury
1. **Pourquoi deux modèles séparés ?** Les stratégies de sortie et les fonctions de perte retenues diffèrent : classification multi-classe pondérée pour les techniques et multi-label BCE pour les tactiques.
2. **Pourquoi les performances chutent-elles en Phase 4 ?** Le format et le domaine des alertes synthétiques diffèrent des textes CTI Q&A d'entraînement ; l'échantillon OOD est aussi très réduit.
3. **Le score affiché est-il une probabilité fiable ?** Non. C'est un score de modèle non calibré, utile pour classer les suggestions, pas une confiance probabiliste validée.
4. **Le système peut-il être utilisé directement dans un SOC ?** Pas en décision autonome. Il faudrait une validation sur des données réelles, une mesure opérationnelle et une validation humaine.
5. **Que signifie la Macro Average Precision 53,08 % contre 61,93 % ?** Les périmètres diffèrent : 14 tactiques au total contre les 12 tactiques ayant au moins un exemple positif.

## Conseils de démonstration
- Préparer Colab et vérifier les fichiers/checkpoints avant le passage.
- Garder une alerte de secours déjà testée si le réseau ou le runtime pose problème.
- Présenter les prédictions comme suggestions du modèle, pas comme vérité terrain.
- Ne pas consacrer trop de temps à l'installation ; montrer le flux alerte → techniques/tactiques → interprétation.
