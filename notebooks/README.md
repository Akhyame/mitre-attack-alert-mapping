# Notebooks du projet

Ce dossier regroupe les notebooks de préparation des données, d'entraînement, d'évaluation et de démonstration.

## Fichiers présents

- `01_Phase2_Dataset_Audit.ipynb` : audit et préparation du dataset de la Phase 2.
- `03_Phase3_Model_Training.ipynb` : entraînement et évaluation des modèles de la Phase 3.
- `04_Phase4_OOD_Evaluation_Reconstructed.ipynb` : reconstruction documentaire de l'évaluation Phase 4 à partir des artefacts enregistrés ; elle ne relance pas l'entraînement ni l'inférence originale.
- `04_Phase4_OOD_Evaluation_Reconstructed (1).ipynb` : copie exécutée dans Colab le 11/12/2026, avec les sorties d'exécution enregistrées. Elle charge les CSV sauvegardés et recalcule les métriques.
- `05_Phase5_Demo_Application.ipynb` : notebook de démonstration Phase 5.
- `Phase5_Demo_Application_Clean.ipynb` : version nettoyée de la démonstration Phase 5.
  
Le notebook historique `Phase5_Demo_Application.ipynb` à la racine du dépôt est conservé séparément.

## Notes importantes

- La Phase 4 repose sur 50 alertes SIEM synthétiques ; ce n'est pas un jeu de données SIEM réel.
- Les deux notebooks Phase 4 sont conservés pour distinguer la reconstruction initiale de la copie exécutée. Le nom du fichier exécuté contient actuellement `(1)` car GitHub a conservé le nom du fichier téléchargé.
- Les deux valeurs de Macro Average Precision Phase 4 sont réconciliées : 53,08 % correspond à la moyenne sur les 14 tactiques (les deux classes sans positifs comptent comme AP=0 dans la moyenne scikit-learn) ; 61,93 % correspond à la moyenne sur les 12 tactiques ayant au moins un exemple positif. Les deux conventions sont maintenant explicitées dans `data/phase4/phase4_final_evaluation_summary.txt` et `docs/results_summary.md`.
- L'exécution Phase 5 a été rapportée comme réussie dans Colab le 11/12/2026. Le notebook présent sur GitHub ne contient pas nécessairement les sorties de cette session.

## Contrôles avant publication

Pour chaque notebook :
- vérifier l'ordre d'exécution des cellules ;
- documenter les fichiers d'entrée et leur provenance ;
- retirer les sorties contenant des informations privées ou des chemins personnels ;
- préciser les versions des dépendances ;
- tester le notebook dans un environnement vierge ;
- distinguer clairement les résultats réellement reproduits des résultats seulement rapportés.

