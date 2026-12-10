# Guide du projet

GradeIPSI est une application de bureau PySide6, en français, pour suivre les notes et la progression des trois années IPSI. Les moyennes et ECTS sont indicatifs ; l'application ne prononce pas de validation officielle. Voir le README pour les règles et fonctionnalités détaillées.

## Économiser les tokens

- Partir de ce plan, puis utiliser `rg` et lire uniquement les sections utiles. Élargir la recherche si les dépendances l'exigent.
- Exclure `.venv`, `__pycache__`, `build`, `dist` et `Output` des recherches ; ne pas lire les fichiers générés sans nécessité.
- Limiter les sorties de commandes, grouper les recherches indépendantes et éviter de relire les mêmes fichiers. Répondre brièvement, avec les résultats et limites utiles.

## Repères

- `main.py` et `gradeipsi/__main__.py` : lancement ; `python main.py` ou `python -m gradeipsi`.
- `gradeipsi/app_data.py` : maquette, paramètres, calculs pondérés et styles.
- `gradeipsi/grade_widgets.py` : saisie et métriques des blocs et années ; `dashboard_widgets.py` : tableau de bord et simulateur.
- `gradeipsi/app_window.py` : fenêtre, synchronisation, historique, sauvegarde JSON et export CSV.
- `gradeipsi/settings_dialog.py`, `ui_icons.py`, `window_titlebar.py` : préférences et composants d'interface.
- `gradeipsi/update_checker.py`, `update_installer.py` : releases et installation Windows. `version.txt`, `images/` et `GradeIPSI.spec` : ressources et construction PyInstaller.

## Invariants

- Préserver les notes et préférences : sauvegarde dans `%APPDATA%/GradeIPSI/notes_data.json`, écriture par fichier temporaire, lecture des anciens formats et migration depuis le répertoire de lancement. Toute évolution du schéma ou des noms de blocs doit gérer les données existantes.
- La simulation ne modifie pas les notes réelles. Conserver la distinction entre moyennes provisoires et complètes, ECTS évalués et ECTS acquis estimés ; les règles de validation restent indicatives.
- Ne pas modifier silencieusement la maquette, les poids ou les ECTS : ils dépendent de la promotion. Les éléments à validation séparée restent hors moyennes et ECTS. Préserver le traitement des anciens noms de blocs.
- Garder l'interface en français, les imports internes relatifs et les chemins des ressources compatibles avec les sources et PyInstaller. Préserver la vérification de taille et SHA-256 des mises à jour et la sauvegarde avant installation.
- Respecter les modifications existantes et les données personnelles. Ne pas utiliser la sauvegarde réelle pour des essais ; isoler les données temporaires.

## Travail et vérification

- Modifier le périmètre nécessaire et suivre les conventions locales. Mettre à jour le README si le comportement, le lancement ou la structure change.
- Les tests de calculs sont dans `tests/` : `python -m unittest discover -s tests`. Aucun fichier de dépendances n'est déclaré. PySide6 est nécessaire au lancement et aux tests de calcul annuel ; PyInstaller sert à la construction avec `python -m PyInstaller --noconfirm --clean GradeIPSI.spec`.
