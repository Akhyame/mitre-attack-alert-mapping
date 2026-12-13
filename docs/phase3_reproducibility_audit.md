# Phase 3 — Audit de reproductibilité et guide d'exécution

## 1. Statut

Le notebook `notebooks/03_Phase3_Model_Training.ipynb` est conservé comme **trace historique des expériences Phase 3**. Il n'est pas encore un notebook propre, linéaire et reproductible de bout en bout.

Cet audit est documentaire : aucun entraînement n'a été relancé, aucun checkpoint n'a été modifié et aucun résultat expérimental n'a été recalculé.

## 2. Modèle de référence à préserver

Le modèle retenu pour la suite du projet est l'expérience **Weighted CE + Logit Adjustment** :

- Encoder : `bert-base-uncased`.
- Architecture : `BERTMultiTaskClassifier`, avec deux sorties (529 techniques et 14 tactiques).
- Cible technique : une classe par exemple, entraînée avec `CrossEntropyLoss` pondérée.
- Cible tactique : multi-label, entraînée avec `BCEWithLogitsLoss`.
- Perte totale : `technique_loss + 0.5 × tactic_loss`.
- Optimiseur : AdamW, learning rate `2e-5`, weight decay `0.01`.
- Entraînement : 3 epochs, batch size 8, warmup ratio 0.10.
- Mixed precision FP16 lorsque CUDA est disponible.
- Correction des logits techniques : priors calculés sur le train uniquement, avec lissage additif ; alpha final utilisé pour l'évaluation : `0.63`.
- Checkpoint CE : `Phase3/model/weighted_ce_experiment/best_bert_multitask_weighted_ce.pt`.

Le seuil tactique `0.32` est le seuil retenu pour l'inférence/démonstration Phase 5. Il ne faut pas le confondre avec le seuil `0.50` utilisé dans l'évaluation OOD Phase 4.

## 3. Constats de l'inspection du notebook

Inspection du fichier sur la branche `main` :

- 128 cellules, toutes de type code ; aucune cellule Markdown.
- Les premières cellules contiennent des chargements et vérifications répétés.
- Le notebook enchaîne plusieurs expériences : baseline BCE, Weighted BCE, puis Weighted CE.
- La préparation Weighted CE est reconstruite dans plusieurs cellules : dataset/dataloader d'abord, puis correction de la structure des clés et recréation des dataloaders.
- Les fonctions `train_one_epoch_ce` et `evaluate_ce` sont définies deux fois ; la seconde définition remplace la première.
- Des cellules de diagnostic intermédiaires utilisent des objets créés dans des cellules antérieures. Exécuter uniquement un extrait isolé peut donc échouer ou utiliser un état différent.
- Les chemins de données et checkpoints pointent vers Google Drive/Colab ; ils ne sont pas portables tels quels vers un autre environnement.
- Le notebook conserve des essais et audits utiles à l'historique, mais ils rendent le parcours d'exécution long et difficile à suivre.

## 4. Point de vigilance sur les labels techniques

L'audit des données a identifié 70 groupes de questions normalisées associés à plusieurs techniques, soit 154 lignes (1,185 % du dataset). Le modèle Weighted CE apprend une seule classe technique par ligne.

Le split par question normalisée évite qu'un même groupe soit réparti entre train, validation et test, mais ne supprime pas les annotations multiples présentes à l'intérieur d'un groupe. Cette limite doit être mentionnée dans l'interprétation des résultats ; elle ne prouve pas à elle seule que les annotations sont erronées.

## 5. Résultats de référence déjà rapportés

Les résultats suivants sont ceux documentés pour l'expérience principale ; ils ne sont pas recalculés par cet audit :

- Test initial au niveau des lignes (2 015 exemples) : Top-1 = 47,59 %, Top-5 = 68,34 %, Macro-F1 = 17,45 % sur 298 classes éligibles.
- Tactiques : Micro-F1 = 83,36 % avec le seuil de validation retenu à 0.32.

Ne pas confondre ces résultats avec la comparaison groupée sur 2 005 exemples réalisée dans l'expérience Phase3B : ce sont des protocoles et des unités d'évaluation différents.

## 6. Procédure sûre pour le notebook actuel

Tant qu'une version nettoyée n'a pas été créée et testée :

1. Ouvrir le notebook dans Google Colab.
2. Vérifier que le fichier CSV préparé de Phase 2 est disponible et que le chemin utilisé par le notebook correspond à son emplacement réel.
3. Vérifier que Google Drive est monté avant les cellules qui sauvegardent les checkpoints.
4. Pour reproduire l'historique complet, exécuter les cellules dans l'ordre du notebook ; ne pas commencer directement à une cellule Weighted CE isolée.
5. Vérifier les dimensions des labels et les chemins de checkpoints avant de lancer un entraînement coûteux.
6. Ne pas écraser le checkpoint de référence pendant un essai. Utiliser un dossier de sortie distinct.
7. Après l'exécution, comparer les résultats aux métriques de référence et noter les versions de Python, PyTorch, Transformers, scikit-learn et le type de GPU.

**Important :** cette procédure décrit les précautions d'utilisation du notebook historique. Elle ne certifie pas qu'une exécution vierge reproduira les checkpoints ou les métriques publiées.

## 7. Actions nécessaires avant de déclarer Phase 3 reproductible

- Créer un notebook distinct, documenté en Markdown, consacré uniquement à l'expérience Weighted CE retenue.
- Regrouper la préparation des données, les mappings, le dataset et les dataloaders dans un pipeline unique.
- Supprimer les définitions et cellules de réparation redondantes, après vérification de leurs dépendances.
- Ajouter des contrôles bloquants : colonnes attendues, partitions, alignement texte-label, nombre de classes et absence de fuite de groupes.
- Séparer clairement entraînement, sélection des hyperparamètres sur validation et évaluation finale sur test.
- Sauvegarder dans un nouveau dossier et vérifier le chargement du checkpoint depuis une session Colab vierge.
- Tester le notebook complet avant de remplacer ou déprécier le notebook historique.

## 8. Décision

Le Weighted CE + Logit Adjustment reste le modèle de référence. Le notebook historique est conservé sans modification. La Phase 3 est **documentée mais pas encore certifiée reproductible de bout en bout**.
