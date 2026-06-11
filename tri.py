import shutil
from pathlib import Path

def trier_dossier(chemin_cible):
    # On convertit le chemin en objet Path pour faciliter les manipulations
    dossier = Path(chemin_cible)

    # On vérifie si le dossier existe vraiment
    if not dossier.exists() or not dossier.is_dir():
        print(f"Erreur : Le chemin '{chemin_cible}' n'est pas un dossier valide.")
        return

    print(f"Tri du dossier : {dossier.resolve()}\n" + "-"*40)

    fichiers_deplaces = 0

    # On parcourt tous les éléments directement présents dans le dossier
    for element in dossier.iterdir():
        # On ne touche qu'aux fichiers (on ignore les dossiers déjà existants)
        if element.is_file():
            # On récupère l'extension (sans le point) et on la passe en majuscules
            # Exemple : '.jpg' devient 'JPG'
            nom_extension = element.suffix[1:].upper()

            # Si le fichier n'a pas d'extension
            if not nom_extension:
                nom_extension = "SANS_EXTENSION"

            # On définit le chemin du dossier de destination
            dossier_destination = dossier / nom_extension

            # On crée le dossier s'il n'existe pas encore (exist_ok évite les erreurs s'il existe déjà)
            dossier_destination.mkdir(exist_ok=True)

            # On définit le chemin final du fichier
            chemin_final_fichier = dossier_destination / element.name

            # déplace le fichier
            try:
                shutil.move(str(element), str(chemin_final_fichier))
                print(f"[OK] {element.name} -> Dossier {nom_extension}")
                fichiers_deplaces += 1
            except Exception as e:
                print(f"[ERREUR] Impossible de déplacer {element.name} : {e}")

    print("-"*40)
    print(f"Terminé ! {fichiers_deplaces} fichier(s) ont été triés.")

# --- CONFIGURATION ---
# Remplacez le chemin ci-dessous par le dossier à trier.
# (ex: "C:/Users/Moi/Downloads" ou "/home/moi/Documents")
DOSSIER_A_TRIER = # Chemin du dossier à trier

# Lancement du script
trier_dossier(DOSSIER_A_TRIER)
