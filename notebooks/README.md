# Notebooks du projet

Ce dossier regroupe les notebooks de préparation des données, d'entraînement, d'évaluation et de démonstration.

## Parcours principal

1. `01_Phase2_Dataset_Audit.ipynb` : audit et préparation du dataset de la Phase 2.
2. `03_Phase3_Model_Training.ipynb` : notebook historique contenant plusieurs expériences successives ; à conserver comme trace, pas comme parcours de reproduction propre.
3. `03_Phase3_Weighted_CE_Reproducible.ipynb` : nouveau pipeline structuré pour réentraîner le modèle Weighted CrossEntropy + Logit Adjustment depuis le CSV préparé. Il utilise une nouvelle destination de sauvegarde et ne remplace aucun checkpoint historique.
4. `03B_Phase3_MultiLabel_Techniques_Experiment.ipynb` : expérience indépendante pour tester les techniques en multi-label, avec agrégation par question normalisée à l'intérieur de chaque partition. Le baseline CE reste inchangé.\n4. `04_Phase4_OOD_Evaluation_Reconstructed.ipynb` : reconstruction documentaire de l'évaluation Phase 4 à partir des artefacts sauvegardés ; ne relance pas l'inférence originale.
6. `04_Phase4_OOD_Evaluation_Reconstructed_Executed_Colab.ipynb` : copie exécutée dans Colab, avec les sorties enregistrées.
7. `05_Phase5_Demo_Application.ipynb` : notebook canonique de démonstration Phase 5. C'est le notebook à ouvrir pour lancer l'application.

L'ancien notebook de démonstration à la racine a été retiré de la branche principale : il contenait un identifiant Google Drive codé en dur et des opérations Drive de déplacement. Le code historique reste consultable dans l'historique Git. Il ne fait pas partie du parcours principal. La copie strictement identique de travail a été supprimée pour éviter un doublon.

## Phase 3 — reproductibilité

L'audit de reproductibilité et les précautions d'exécution de la Phase 3 sont documentés dans [`docs/phase3_reproducibility_audit.md`](../docs/phase3_reproducibility_audit.md). Le notebook historique reste inchangé. Le nouveau notebook propre fournit un pipeline de réentraînement autonome, mais il n'est pas encore certifié tant qu'il n'a pas été exécuté intégralement dans un runtime Colab vierge. Il entraîne de nouveaux poids et ne prétend pas restaurer à l'identique les checkpoints historiques.

## Vérification de la démonstration Phase 5

L'exécution complète du notebook canonique a été vérifiée dans une session Google Colab le 11/12/2026 :

- chargement réussi des deux checkpoints BERT ;
- cohérence des mappings : 529 techniques et 14 tactiques ;
- sorties des modèles : `(1, 529)` pour les techniques et `(1, 14)` pour les tactiques ;
- test d'inférence réussi sur des alertes de démonstration ;
- interface Gradio 6.33.0 lancée et testée ; après correction du message du seuil, l'utilisateur a relancé le notebook canonique et confirmé l'affichage `Aucune tactique ne dépasse le seuil de 0.32.`.

Cette vérification confirme le fonctionnement dans la session Colab utilisée. Elle ne constitue pas encore une reproduction indépendante dans un environnement vierge. Les avertissements Hugging Face concernant l'absence de token et l'avertissement Gradio sur le déplacement du paramètre `theme` n'ont pas bloqué l'exécution.

## Notes importantes

- La Phase 4 repose sur 50 alertes SIEM synthétiques ; ce n'est pas un jeu de données SIEM réel.
- Les deux valeurs de Macro Average Precision Phase 4 sont réconciliées : 53,08 % correspond à la moyenne sur les 14 tactiques ; 61,93 % correspond à la moyenne sur les 12 tactiques ayant au moins un exemple positif.
- Les sorties Colab peuvent contenir des chemins personnels ou des données de session. Les notebooks publiés doivent être vérifiés avant d'enregistrer leurs outputs.

## Contrôles avant publication

Pour chaque notebook :
- vérifier l'ordre d'exécution des cellules ;
- documenter les fichiers d'entrée et leur provenance ;
- retirer les sorties contenant des informations privées ou des chemins personnels ;
- préciser les versions des dépendances ;
- distinguer clairement les résultats reproduits des résultats seulement rapportés.
