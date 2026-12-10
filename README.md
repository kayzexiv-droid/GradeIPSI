# GradeIPSI

GradeIPSI est une application de bureau destinée au suivi de la scolarité du
cursus **Image Photonique & Smart Industries (IPSI)**. Elle permet de saisir
les notes et l'avancement des modules, de suivre des moyennes et des ECTS
estimés, puis de tester des objectifs sans modifier les résultats enregistrés.

L'interface est en français et s'appuie sur Python et PySide6 (Qt).

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Cursus intégré](#cursus-intégré)
- [Calculs et interprétation](#calculs-et-interprétation)
- [Installation et lancement](#installation-et-lancement)
- [Utilisation](#utilisation)
- [Préférences](#préférences)
- [Sauvegarde et export](#sauvegarde-et-export)
- [Raccourcis clavier](#raccourcis-clavier)
- [Développement et création de l'exécutable](#développement-et-création-de-lexécutable)
- [Structure du projet](#structure-du-projet)
- [Limites et précautions](#limites-et-précautions)

## Fonctionnalités

- Saisie des notes sur 20, du statut et de la note d'alternance pour chacune
  des trois années IPSI.
- Saisie du score TOEIC, avec un objectif configurable (785 points par défaut).
- Calcul des moyennes par bloc et des synthèses annuelles pondérées par les
  poids des modules et les ECTS configurés.
- Indication de la couverture des notes, des blocs complets, des ECTS évalués
  et d'une estimation des ECTS acquis.
- Estimation de la note moyenne à obtenir sur les modules restants pour viser
  un objectif de bloc.
- Tableau de bord annuel avec indicateurs, graphiques de progression et liste
  des modules triable par statut ou par note.
- Recherche de modules et filtres par statut ou par absence de note.
- Simulateur de notes hypothétiques pour étudier l'effet d'un scénario sur un
  bloc et sur la projection annuelle. Le scénario ne remplace jamais les notes
  réelles.
- Enregistrement automatique local, sauvegarde JSON manuelle, export CSV et
  historique Annuler/Rétablir.
- Thème sombre ou clair, couleur d'accentuation, police, échelle de l'interface
  et résolution de la fenêtre.
- Vérification des nouvelles versions au démarrage et dans **Préférences →
  Rechercher des mises à jour…**. Dans la version Windows installée, le bouton
  **Installer et redémarrer** télécharge la mise à jour, sauvegarde les notes,
  puis ferme et relance GradeIPSI. Windows peut demander l'autorisation
  administrateur.
- Accès au dépôt GitHub de l'application depuis la toolbar avec « À propos ».

## Cursus intégré

La maquette fournie dans l'application est répartie ainsi :

| Année | Blocs |
| --- | --- |
| Année 1 (IPSI 1) | Fondamentaux pour l'ingénieur, Image, Optique, Smart Industries, Vision, Projet IPSI et Environnement Professionnel |
| Année 2 (IPSI 2) | Bloc Optique, Bloc Image, Bloc Vision, Bloc Fondamentaux, Bloc Smart Industries et Bloc Projet IPSI |
| Année 3 (IPSI 3) | Semestres 9 et 10, chacun avec Système Photonique, Smart système d'imagerie, Projets Innovation et Apprentissage |

Chaque bloc contient les modules, leurs poids respectifs et une valeur d'ECTS.
En IPSI 3, les onglets **Semestre 1 · S9** et **Semestre 2 · S10** séparent la
saisie. Le dashboard regroupe les deux semestres. Chaque semestre totalise
30 ECTS, dont 15 pour son bloc Apprentissage. Les éléments à validation
séparée figurent dans le suivi, hors moyennes et ECTS. Les données sont définies
dans `app_data.py`.

Pour le bloc Apprentissage du S10, le PDF indique 90 % pour la soutenance et
100 % pour le projet professionnel. L'application conserve ces coefficients
et calcule la moyenne pondérée en divisant par leur somme, 190. Les anciennes
notes des modules d'IPSI 3 sont reprises dans le S10. L'ancienne note globale
d'alternance reste consultable hors moyenne.

## Calculs et interprétation

- Une note de module est comprise entre **0 et 20**. Les poids des modules
  déterminent la moyenne pondérée de leur bloc.
- La **moyenne provisoire d'un bloc** utilise les notes déjà saisies. La
  **moyenne complète** n'est affichée que lorsque toutes les notes pondérées
  du bloc sont renseignées.
- La **moyenne provisoire annuelle** estime la contribution des blocs au
  prorata de leur couverture de notes et de leurs ECTS. La moyenne des
  **éléments complets** ne prend en compte que les blocs entièrement notés et
  l'alternance si sa note est saisie.
- Les ECTS évalués correspondent aux blocs complets et à l'alternance notée.
  Les ECTS acquis affichés sont une estimation fondée sur le seuil configuré.
- Par défaut, le seuil indicatif est de **10/20**. Une règle facultative permet
  aussi d'exiger une note minimale dans chaque module d'un bloc. Elle est
  désactivée par défaut et ne doit être activée que si le règlement de la
  formation applicable le prévoit.
- Les notes à viser sont des projections mathématiques : elles supposent une
  même moyenne sur les modules non notés. Le simulateur annuel exclut les
  autres blocs incomplets de sa projection.

Ces indicateurs sont des aides au suivi personnel. Ils ne constituent ni une
validation académique, ni un relevé officiel, ni une décision de jury.

> **À vérifier :** la maquette actuellement incluse totalise 81 ECTS en année 1,
> 60 ECTS en année 2 et 60 ECTS en année 3, alternance comprise. L'application
> signale les années dont le total configuré diffère de 60 ECTS, mais ne corrige
> pas les valeurs. Vérifiez les blocs et les ECTS avec la maquette officielle
> correspondant à votre promotion avant d'interpréter les résultats.

## Installation et lancement

### Prérequis

- Windows est la plateforme visée par les scripts de packaging fournis.
- Python 3 et `pip`, avec une version prise en charge par PySide6.

Le dépôt ne fournit pas actuellement de fichier `requirements.txt`. PySide6
est la dépendance nécessaire pour lancer l'application depuis les sources.

### Depuis PowerShell

À la racine du projet :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install PySide6
python main.py
```

Le lancement par paquet est aussi disponible avec `python -m gradeipsi`.

Si l'activation de l'environnement virtuel est bloquée, appelez directement
son interpréteur :

```powershell
.\.venv\Scripts\python.exe -m pip install PySide6
.\.venv\Scripts\python.exe main.py
```

## Utilisation

### Suivre une année

1. Choisissez l'année à l'aide du sélecteur en haut de la fenêtre. Elle est
   partagée entre **Dashboard**, **Modules** et **Simulateur**. Ces vues sont
   accessibles depuis les icônes à gauche. Le menu **Affichage → Volet de
   navigation** permet de masquer ou d'afficher ces icônes.
2. Dans **Modules**, repérez la section du bloc et saisissez les notes
   disponibles. Les notes acceptées vont de 0 à 20.
3. Mettez à jour le statut de chaque module : **Pas commencé**, **En cours** ou
   **Terminé**. Le statut est indépendant de la saisie de la note.
4. Renseignez, si nécessaire, la note d'alternance sur 20 et le score TOEIC
   (de 0 à 990).
5. Consultez le **Dashboard** pour retrouver les moyennes, la complétude, les
   ECTS estimés, le graphique par bloc et le détail triable des modules.

La barre de recherche de la vue Modules filtre les noms de modules. Le menu
de filtre permet d'afficher tous les états, un état particulier ou les modules
sans note.

### Simuler un objectif

Dans **Simulateur**, choisissez un bloc et modifiez les notes du
scénario. Les indicateurs présentent notamment la moyenne réelle provisoire,
la moyenne simulée, la moyenne nécessaire pour atteindre l'objectif du bloc
et une projection annuelle. Le bouton de réinitialisation recharge les notes
réelles dans le scénario. Les saisies de simulation restent séparées des notes
enregistrées.

### Réglages et édition

Le menu **Préférences** permet de configurer l'apparence, les seuils indicatifs,
la règle facultative de note minimale par module et l'objectif TOEIC.

La résolution de fenêtre se règle dans **Préférences > Paramètres**. Le mode
**Automatique** conserve le dimensionnement adapté à l'écran; les résolutions
prédéfinies sont limitées à l'espace disponible. Le réglage d'échelle de
l'interface reste indépendant.

Dans **Modules**, le relevé présente une section par bloc et des colonnes pour
la saisie des notes et des états. Les icônes de la barre d'outils permettent de
sauvegarder et d'exporter. Les raccourcis `Ctrl+Z`, `Ctrl+Y` et `F11`
permettent d'annuler, de rétablir et de basculer en plein écran.

## Préférences

Valeurs initiales de l'application :

| Préférence | Valeur par défaut |
| --- | --- |
| Thème | Sombre |
| Police | Segoe UI |
| Taille du texte | 10 px |
| Échelle de l'interface | 100 % |
| Résolution de la fenêtre | Automatique |
| Mode d'affichage | Confortable |
| Seuil indicatif | 10/20 |
| Note minimale par module | Désactivée (valeur réglable : 6/20 par défaut) |
| Objectif TOEIC | 785 points |

Les seuils et objectifs peuvent être adaptés dans **Préférences > Paramètres**.
Ils ne modifient pas les notes saisies.

## Sauvegarde et export

- Les notes et les préférences sont enregistrées automatiquement dans
  `%APPDATA%\GradeIPSI\notes_data.json` (par exemple
  `C:\Users\<utilisateur>\AppData\Roaming\GradeIPSI\notes_data.json`). Le
  dossier est créé automatiquement. Le menu **Fichier > Enregistrer JSON**
  (ou `Ctrl+S`) force aussi une sauvegarde.
- `notes_data.json` est un fichier local lisible au format JSON. Pensez à en
  conserver une copie si vous souhaitez transférer ou archiver vos données.
- Si aucune sauvegarde AppData n'existe mais qu'un ancien `notes_data.json`
  est présent dans le dossier de lancement, l'application le charge puis en
  copie le contenu vers AppData. Le fichier d'origine n'est pas supprimé.
- **Fichier > Exporter CSV** (ou `Ctrl+E`) crée un fichier CSV en UTF-8 avec
  séparateur point-virgule. Il comprend les notes, états, poids, ECTS,
  complétudes, moyennes et diagnostics indicatifs.
- L'application propose un historique Annuler/Rétablir limité aux 100 derniers
  instantanés. Effacer toutes les notes peut être annulé avec `Ctrl+Z`.
- L'export CSV est une sortie de rapport ; il n'existe pas de fonction
  d'importation de CSV dans l'application.

## Raccourcis clavier

| Raccourci | Action |
| --- | --- |
| `Ctrl+S` | Enregistrer le fichier JSON |
| `Ctrl+E` | Exporter les données en CSV |
| `Ctrl+Z` | Annuler |
| `Ctrl+Y` | Rétablir |
| `Ctrl+F` | Placer le curseur dans la recherche de modules |
| `F11` | Activer ou quitter le plein écran |
| `Ctrl+Q` | Quitter l'application |
| `Entrée` dans une note | Passer au module suivant du bloc |

## Développement et création de l'exécutable

Pour lancer l'application pendant le développement, installez PySide6 dans
l'environnement Python puis exécutez `python main.py` depuis la racine du
projet.

Les tests de calculs s'exécutent depuis la racine avec
`python -m unittest discover -s tests`. Ils n'ouvrent pas l'interface et
n'utilisent pas les données personnelles. Le test des métriques annuelles
nécessite PySide6 ; il est ignoré si cette dépendance est absente.
Le fichier peut aussi être lancé directement avec `python tests/test_calculs.py`.

La configuration PyInstaller est fournie dans `GradeIPSI.spec`. Pour créer la
version Windows depuis un environnement où PySide6 et PyInstaller sont
installés :

```powershell
python -m pip install PySide6 PyInstaller
python -m PyInstaller --noconfirm --clean GradeIPSI.spec
```

Le dossier produit est `dist\GradeIPSI`. Pour distribuer la version construite,
conservez le dossier complet et lancez `GradeIPSI.exe` à l'intérieur : ce n'est
pas un exécutable autonome à déplacer seul.

Pour proposer une mise à jour intégrée, compilez l'installateur Inno Setup avec
le même `AppId`, puis joignez `GradeIPSI_setup.exe` à la release GitHub. Le tag
de la release doit correspondre à `version.txt` (par exemple `v1.2.0` pour
`1.2.0`). GradeIPSI vérifie la taille et l'empreinte SHA-256 fournies par
GitHub avant de lancer l'installation. La mise à jour intégrée nécessite une
installation Windows existante créée par Inno Setup.

## Structure du projet

| Fichier | Rôle |
| --- | --- |
| `main.py` | Lanceur compatible à la racine du projet |
| `gradeipsi/__main__.py` | Point d'entrée de l'application Qt (`python -m gradeipsi`) |
| `gradeipsi/app_window.py` | Fenêtre principale, menus, sauvegarde, export et historique |
| `gradeipsi/app_data.py` | Maquette IPSI, paramètres par défaut, calculs et styles |
| `gradeipsi/grade_widgets.py` | Saisie des notes, cartes de blocs et synthèses annuelles |
| `gradeipsi/dashboard_widgets.py` | Tableau de bord annuel, graphiques et simulateur |
| `gradeipsi/settings_dialog.py` | Dialogue des préférences |
| `gradeipsi/ui_icons.py`, `gradeipsi/window_titlebar.py` | Icônes et barre de titre |
| `gradeipsi/update_checker.py` | Vérification des releases GitHub |
| `gradeipsi/update_installer.py` | Téléchargement, vérification et installation de la mise à jour |
| `gradeipsi/__init__.py` | Déclaration du paquet applicatif |
| `tests/test_calculs.py` | Tests indépendants des calculs de notes et d'ECTS |
| `version.txt` | Version lue par le vérificateur de mises à jour |
| `GradeIPSI.spec` | Configuration de construction PyInstaller |

## Limites et précautions

- La maquette, les pondérations et les ECTS doivent être vérifiés pour chaque
  promotion. L'application les utilise tels qu'ils sont configurés et ne les
  synchronise pas avec un établissement.
- Une moyenne provisoire ou un ECTS acquis estimé ne vaut pas validation
  officielle. Le règlement des études et la décision du jury prévalent.
- Les notes et paramètres sont stockés localement. La vérification des mises à
  jour interroge GitHub, mais les notes ne sont pas envoyées par cette
  fonctionnalité.
- La vérification des releases nécessite un accès réseau ; son échec n'empêche
  pas l'utilisation de l'application.
