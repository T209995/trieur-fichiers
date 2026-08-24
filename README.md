# trieur-fichiers

**Description**

*Vous avez un dossier "Téléchargements" ou "Documents" rempli de fichiers en désordre ? Ce script parcourt un dossier cible, identifie l'extension de chaque fichier (ex: .jpg, .pdf, .mp4) et les déplace automatiquement dans des dossiers nommés selon ces extensions (ex: /JPG, /PDF, /MP4).*

***Les fichiers sans extension sont regroupés dans un dossier dédié nommé SANS_EXTENSION.***

**Fonctionnalités**

*Organisation automatique* : Crée automatiquement les dossiers nécessaires.

*Gestion des extensions* : Convertit les extensions en majuscules pour une uniformité parfaite.

*Gestion des fichiers sans extension* : Regroupe les fichiers atypiques au même endroit.

*Sécurité* : Utilise la bibliothèque standard pathlib pour des manipulations de chemins robustes et shutil pour le déplacement des fichiers.

**Prérequis**

Python 3.x installé sur votre machine.

Aucune bibliothèque externe n'est requise.

**Installation**

Clonez ce dépôt ou téléchargez le fichier tri.py.

Ouvrez le fichier tri.py avec votre éditeur de code préféré.

**Configuration**

Modifiez la variable DOSSIER_A_TRIER pour indiquer le chemin du dossier que vous souhaitez organiser :

# Exemple pour Windows
DOSSIER_A_TRIER = "C:/Users/VotreNom/Downloads"

# Exemple pour Linux
DOSSIER_A_TRIER = "/home/utilisateur/Vidéos"

**Utilisation**

Ouvrez un terminal dans le répertoire contenant le script et lancez la commande suivante :

python tri.py

Le script affichera la progression du tri dans votre terminal et vous indiquera le nombre total de fichiers déplacés.

**Contribution**

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une Issue ou à soumettre une Pull Request pour toute amélioration.

**Licence**

Ce projet est sous licence MIT. Voir le fichier LICENSE pour plus de détails.
