import re
from collections import Counter

DOSSIER = "ressources/"
TEL = DOSSIER + "numero_tel.txt"
CARNET = DOSSIER + "nom_num.txt"


INTERNATIONAL_DEBUT = re.compile(r"\+")


def lignes_utiles(chemin):
    """Génère les lignes non vides, sans le \\n final."""
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne:
                yield ligne


def ecrire(chemin, lignes):
    """Écrit une ligne par élément (UTF-8, \\n)."""
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        for ligne in lignes:
            f.write(ligne + "\n")
    print(f"{chemin} : {len(lignes)} ligne(s)")


def question_2_1():
    """Lignes qui commencent par + (re.match teste le début de la chaîne)."""
    res = [l for l in lignes_utiles(TEL) if INTERNATIONAL_DEBUT.match(l)]
    ecrire("numeros_internationaux.txt", res)
    print("verbose")

question_2_1()
