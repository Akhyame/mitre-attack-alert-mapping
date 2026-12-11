# Audit technique initial — dépôt MITRE ATT&CK Alert Mapping

Date : 11 décembre 2026  
Périmètre : dépôt GitHub `main`, notebooks, artefacts Phase 4, configuration, tests et démonstration Phase 5.

## 1. Verdict provisoire

**Le projet fonctionne comme démonstrateur académique, mais les résultats ne justifient pas une utilisation autonome pour classifier des alertes SIEM réelles.** Les performances in-distribution sont mesurables sur le test CTI, tandis que l'expérience OOD synthétique révèle une baisse importante.

Les tests CI des artefacts Phase 4 passent. Cela confirme la cohérence arithmétique des CSV sauvegardés, pas la reproductibilité indépendante de l'entraînement ou de l'inférence.

## 2. Éléments vérifiés

- Le dépôt contient 28 fichiers avant nettoyage final ; le parcours notebook Phase 2 à Phase 5 est présent.
- Phase 2 : 12 999 exemples ; split par groupes 9 008 / 1 976 / 2 015 ; 529 techniques et 14 tactiques.
- Le notebook Phase 3 montre zéro groupe de question normalisée partagé entre partitions.
- Les 12 999 lignes ont une seule technique chacune ; la technique est donc traitée comme une classification multi-classe single-label.
- Le modèle de techniques sélectionné utilise Weighted CrossEntropy et logit adjustment (alpha 0,63).
- Le modèle de tactiques sélectionné est un checkpoint Baseline BCE séparé.
- La démonstration Phase 5 charge deux checkpoints complets distincts et vérifie les dimensions 529 et 14.
- Les priors de techniques de Phase 5 sont reconstruits depuis la partition train uniquement avec lissage de Laplace.
- L'interface Gradio utilise `share=False` et indique que les scores ne sont pas calibrés.
- Le workflow GitHub Actions Phase 4 a terminé avec succès le 11/12/2026 : [résultat CI](https://github.com/Akhyame/mitre-attack-alert-mapping/actions/runs/48801026737).

## 3. Exactitude des prédictions : ce que disent les données

### Test in-distribution (textes CTI)

| Tâche | Mesure | Résultat |
|---|---|---:|
| Technique | Top-1 | 47,59 % |
| Technique | Top-5 | 68,34 % |
| Technique | Macro-F1, 298 classes éligibles | 17,45 % |
| Tactique | Micro-F1 | 83,36 % |

Ces chiffres mesurent le comportement sur le test tenu à l'écart du dataset CTI. Ils ne garantissent pas les mêmes performances sur des alertes SOC/EDR.

### Test OOD (50 alertes SIEM synthétiques)

| Tâche | Mesure | Résultat |
|---|---|---:|
| Technique | Top-1 | 12 % (6/50) |
| Technique | Top-5 | 36 % (18/50) |
| Technique | Macro-F1 | 6,34 % |
| Tactique | Micro-F1 | 55,05 % |
| Tactique | Macro-F1 | 34,15 % |
| Tactique | Exactitude de l'ensemble des tactiques | 38 % (19/50) |
| Tactique | Hamming loss | 7 % |

**Interprétation :** sur ce petit jeu OOD, la technique exacte est souvent mal classée. Les tactiques sont meilleures en micro-F1, mais seulement 19 alertes sur 50 ont l'ensemble exact des tactiques. Cela ne permet pas de considérer les prédictions comme fiables pour une décision SOC.

Les alertes sont synthétiques. Une note d'audit du projet signale huit alertes dont les preuves textuelles sont faibles ou ambiguës ; cette revue détaillée doit être archivée avec ses justifications avant de traiter les labels comme une vérité terrain solide.


### Sensibilité exploratoire au seuil tactique 0,32

À partir de la matrice de probabilités Phase 4 sauvegardée, un recalcul descriptif au seuil 0,32 donne : précision micro 64,52 %, rappel micro 61,54 %, Micro-F1 62,99 %, subset accuracy 46 % (23/50) et Hamming loss 6,71 %. Au seuil 0,50, les valeurs sont respectivement 68,18 %, 46,15 %, 55,05 %, 38 % et 7 %.

Ce calcul est une analyse de sensibilité du seuil sur les mêmes 50 alertes, pas une nouvelle évaluation indépendante ni un seuil optimisé sur OOD. Le résultat officiel Phase 4 reste celui documenté à 0,50. Le seuil 0,32 de Phase 5 est issu de la validation in-distribution. Ne pas choisir un seuil en fonction des labels OOD pour annoncer une performance.

### Prédictions de l'interface

Une prédiction affichée pour une alerte saisie manuellement ne peut pas être déclarée correcte sans annotation de référence indépendante. Les deux essais de démonstration prouvent que le pipeline renvoie des résultats, pas que ces résultats sont vrais.

Le Top-5 technique est un classement de candidats. Le modèle technique est entraîné en single-label CrossEntropy, il ne confirme pas que cinq techniques se sont toutes produites dans l'alerte.

## 4. Constats et actions

### A-01 — Seuil tactique de Phase 5 incohérent avec le résultat annoncé

- **Sévérité : Haute**
- **Type :** erreur de configuration confirmée, correction appliquée.
- **Preuve :** Phase 3 sélectionne le seuil 0,32 sur validation pour le checkpoint Baseline BCE et rapporte un test Micro-F1 de 0,8336. Le notebook Phase 5 utilisait initialement 0,50 avec le même checkpoint.
- **Impact :** l'interface ne reproduisait pas le réglage associé au score de 83,36 %.
- **Correction :** le notebook Phase 5 utilise maintenant `TACTIC_THRESHOLD = 0.32`. Phase 4 conserve 0,50 pour son évaluation OOD.
- **À faire :** réexécuter le notebook Phase 5 dans Colab après cette modification et archiver le résultat.

### A-02 — Généralisation OOD insuffisante

- **Sévérité : Haute**
- **Type :** limitation expérimentale confirmée par les artefacts.
- **Preuve :** 6/50 Top-1 technique, 18/50 Top-5, tactiques exactes 19/50.
- **Impact :** le modèle ne doit pas être présenté comme outil fiable ou autonome pour des alertes SIEM réelles.
- **Correction :** présenter Phase 4 comme une expérience exploratoire de changement de domaine ; proposer la validation sur un dataset SIEM réel annoté comme perspective.

### A-03 — Vérité terrain OOD à consolider

- **Sévérité : Haute**
- **Type :** risque à vérifier.
- **Preuve :** les labels Phase 4 sont attachés à des alertes synthétiques ; le projet mentionne huit descriptions avec preuves textuelles faibles ou ambiguës.
- **Impact :** une mesure calculée correctement peut quand même être trompeuse si les labels de référence sont discutables.
- **Correction :** produire une feuille d'annotation par alerte : indices textuels, technique justifiée, tactiques applicables, source ATT&CK, annotateur et niveau d'ambiguïté. Faire valider par un second annotateur.

### A-04 — Portée du classifieur technique

- **Sévérité : Moyenne**
- **Type :** limite de formulation confirmée.
- **Preuve :** chaque ligne Phase 2 porte une seule technique et le modèle final utilise CrossEntropy. L'application retourne Top-5.
- **Impact :** le Top-5 ne signifie pas que cinq techniques sont présentes dans l'alerte.
- **Correction :** employer les termes « Top-5 des techniques candidates » et préciser que le modèle actuel classe une technique principale ; une détection multi-label nécessiterait une formulation et une évaluation dédiées.

### A-05 — Groupes de questions avec labels contradictoires

- **Sévérité : Moyenne**
- **Type :** risque de qualité des données confirmé.
- **Preuve :** le notebook Phase 3 relève 70 groupes de questions normalisées associés à plusieurs techniques, soit 154 lignes (1,185 % du dataset).
- **Impact :** le group split évite que le même groupe traverse les partitions, mais les exemples contradictoires dans un même groupe peuvent ajouter du bruit de supervision.
- **Correction :** examiner les 70 groupes ; fusionner les labels si justifiés, sinon choisir une règle de résolution ou exclure les cas ambigus avec justification. Recalculer les métriques si les labels changent.

### A-06 — Reproductibilité du notebook Phase 3

- **Sévérité : Moyenne**
- **Type :** dette de reproductibilité confirmée.
- **Preuve :** 128 cellules code sans cellules Markdown, environ 1,15 Mo et 208 sorties enregistrées ; le notebook contient plusieurs expériences successives et des étapes de chargement manuel.
- **Impact :** difficile à rejouer proprement, auditer et expliquer au jury.
- **Correction :** créer un notebook final propre ou un script d'entraînement versionné, avec configuration, graine, versions, ordre d'exécution et checkpoints documentés. Conserver le notebook exploratoire comme archive.

### A-07 — Couverture limitée des tests automatisés

- **Sévérité : Moyenne**
- **Type :** limite de couverture confirmée.
- **Preuve :** le workflow CI teste l'alignement et les métriques des artefacts Phase 4 ; il ne charge pas les checkpoints et ne teste pas l'inférence Phase 5.
- **Impact :** les tests verts ne prouvent pas que le modèle prédit correctement ni que le notebook complet est reproductible.
- **Correction :** ajouter des tests unitaires de preprocessing, reconstruction des mappings, prior calculation, shapes et chargement des checkpoints de confiance ; ajouter un smoke test d'inférence quand les poids seront accessibles de façon reproductible.

### A-08 — Dépendances et artefacts manquants

- **Sévérité : Moyenne**
- **Type :** risque de reproductibilité.
- **Preuve :** `requirements.txt` épingle torch 2.14.1 sans spécifier le canal CUDA ; les checkpoints et le CSV Phase 2 ne sont pas dans le dépôt ; `src/` ne contient pas encore d'implémentation réutilisable.
- **Impact :** un clone du dépôt seul ne suffit pas à reconstruire et lancer le système.
- **Correction :** documenter un environnement Colab vérifié et un chemin local distinct ; documenter les versions CUDA/PyTorch compatibles, la provenance, les empreintes SHA-256 et les instructions d'accès aux artefacts. Ne pas publier de secrets ou de données sous licence non autorisée.

### A-09 — Ancien notebook Phase 5 à la racine

- **Sévérité : Moyenne**
- **Type :** risque de sécurité/hygiène confirmé, correction appliquée.
- **Preuve :** l'ancien notebook contenait un identifiant de fichier Google Drive codé en dur et des appels Google Drive API pouvant déplacer un notebook.
- **Correction :** ancien fichier retiré de la branche principale le 11/12/2026 ; la version propre canonique reste dans `notebooks/05_Phase5_Demo_Application.ipynb`. L'ancienne version demeure dans l'historique Git.

## 5. Vérifications encore nécessaires

1. Réexécuter Phase 5 dans Colab après le passage du seuil tactique à 0,32.
2. Vérifier plusieurs alertes avec un jeu de référence annoté indépendamment, pas seulement des exemples libres.
3. Revoir les 50 labels OOD et documenter les huit cas ambigus.
4. Reproduire indépendamment les métriques Phase 3 et Phase 4 à partir des artefacts originaux.
5. Faire examiner le dépôt par deux consultants indépendants, puis confronter leurs remarques à des preuves reproductibles.

## 6. Position pour la présentation

Formulation défendable :

« Le projet propose un pipeline BERT de classement de textes de cybersécurité vers MITRE ATT&CK. Sur le test CTI, le classement technique atteint 47,59 % en Top-1 et 68,34 % en Top-5 ; la prédiction des tactiques atteint 83,36 % de Micro-F1 avec un seuil sélectionné sur validation. Une expérience exploratoire sur 50 alertes SIEM synthétiques montre une baisse de généralisation (12 % Top-1 technique et 55,05 % Micro-F1 tactique). Le système est donc un démonstrateur d'aide à l'analyse, pas un moteur de décision SOC autonome. »

## 7. État

- [x] Inventaire du dépôt et lecture des notebooks et documents clés.
- [x] Contrôle des métriques Phase 4 à partir des CSV sauvegardés.
- [x] Vérification du workflow CI Phase 4.
- [x] Identification et correction du seuil tactique de Phase 5.
- [x] Retrait de l'ancien notebook contenant un identifiant Drive codé en dur.
- [ ] Nouvelle exécution Colab après correction.
- [ ] Reproduction indépendante des expériences.
- [ ] Revue indépendante Claude et Manus.
