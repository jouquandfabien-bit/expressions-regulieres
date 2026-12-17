import re
from collections import Counter

DOSSIER = "ressources/"
TEL = DOSSIER + "numero_tel.txt"
CARNET = DOSSIER + "nom_num.txt"


#INTERNATIONAL_DEBUT = re.compile(r"\+")
#FRANCAIS = re.compile(r"\+33\d{9}")
ALLEMAND = re.compile(r"\+49\d{10,11}") 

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


def question_2_3():
    res = [l for l in lignes_utiles(TEL) if ALLEMAND.fullmatch(l)]
    ecrire("numeros_allemands.txt", res)




question_2_3()
