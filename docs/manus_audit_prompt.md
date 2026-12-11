# Prompt de revue indépendante — Manus

Tu es un consultant indépendant en Machine Learning appliqué à la cybersécurité. Réalise une revue critique du projet académique suivant :

Repository : https://github.com/Akhyame/mitre-attack-alert-mapping  
Titre : « Cartographie automatique des alertes vers MITRE ATT&CK ».

Ne te contente pas du README. Inspecte les notebooks Phase 2, Phase 3, Phase 4 et Phase 5, les CSV Phase 4, les tests, le workflow GitHub Actions, les dépendances et la documentation. Ne suppose jamais qu'un checkpoint ou dataset absent du dépôt est disponible. Si une vérification est impossible, dis-le.

## Questions prioritaires

1. Les labels techniques et tactiques sont-ils extraits correctement et cohérents avec MITRE ATT&CK ?
2. Le split group-aware évite-t-il les fuites ? Que faire des 70 groupes normalisés avec labels techniques contradictoires ?
3. La formulation single-label CrossEntropy pour les techniques est-elle cohérente avec l'objectif de cartographie d'alertes ? Le Top-5 est-il correctement présenté comme un classement de candidats ?
4. Les modèles, losses, class weights, priors, alpha=0.63 et seuils sont-ils correctement implémentés ?
5. Le seuil tactique 0.32 choisi sur validation pour le checkpoint Baseline BCE doit-il être celui de l'application Phase 5 ? Distingue-le du seuil 0.50 utilisé dans l'évaluation OOD Phase 4.
6. Les métriques Phase 3 et Phase 4 sont-elles correctement calculées et présentées ? Vérifie le périmètre de Macro-F1 et de Macro Average Precision.
7. Les 50 alertes Phase 4 synthétiques sont-elles annotées avec des preuves suffisantes ? Distingue validité d'un ID ATT&CK, association taxonomique technique-tactique et preuve que le comportement s'est produit dans l'alerte.
8. Les résultats OOD (12 % Top-1, 36 % Top-5 technique ; 55,05 % Micro-F1 tactique ; 38 % exact tactic-set match) permettent-ils quelles conclusions, et lesquelles sont interdites ?
9. L'application Gradio charge-t-elle correctement les deux checkpoints et présente-t-elle les scores avec prudence ?
10. Le dépôt est-il reproductible, sécurisé et défendable académiquement ?

## Faits du projet à vérifier, pas à accepter aveuglément

- 12 999 exemples préparés ; train/validation/test = 9 008 / 1 976 / 2 015.
- 529 techniques, 14 tactiques.
- Backbone bert-base-uncased, max_length 256.
- Modèle technique : Weighted CrossEntropy + logit adjustment, alpha 0.63.
- Modèle tactique de l'application : checkpoint Baseline BCE séparé.
- Test CTI : technique Top-1 47.59 %, Top-5 68.34 %, Macro-F1 17.45 % sur 298 classes éligibles ; tactique Micro-F1 83.36 % avec seuil 0.32.
- Phase 4 OOD : 50 alertes synthétiques ; technique Top-1 12 %, Top-5 36 %, Macro-F1 6.34 % ; tactique Micro-F1 55.05 %, Macro-F1 34.15 %, exact set match 38 %, Hamming loss 7 %.
- Phase 4 utilise seuil tactique 0.50 ; Phase 5 a été corrigée pour utiliser 0.32. La version corrigée doit encore être exécutée dans Colab.
- Les scores ne sont pas des probabilités de confiance calibrées.
- L'ancienne copie Phase 5 à la racine a été retirée car elle contenait un identifiant Drive codé en dur et des opérations de déplacement via Google Drive API.

## Format obligatoire du rapport

Pour chaque constat :
- Sévérité : Critique / Haute / Moyenne / Faible.
- Statut : erreur confirmée / risque à vérifier / suggestion.
- Fichier et cellule ou ligne exacte.
- Preuve vérifiable.
- Impact scientifique ou technique.
- Correction recommandée.
- Dire si cela change les métriques ou seulement la documentation.

Termine par :
A. Verdict général : prêt / prêt après corrections / pas prêt.
B. Les cinq risques les plus importants.
C. Les affirmations du rapport qui doivent être nuancées.
D. Les tests supplémentaires indispensables.
E. Un plan de correction priorisé.

Ne réécris pas tout le projet. Ne recommande pas un réentraînement sans preuve d'un défaut méthodologique. Ne fabrique pas de sources, de tests ou de résultats. Sois critique mais distingue les erreurs prouvées des préférences personnelles.
