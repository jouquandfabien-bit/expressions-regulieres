import re
from collections import Counter

DOSSIER = "ressources/"
TEL = DOSSIER + "numero_tel.txt"
CARNET = DOSSIER + "nom_num.txt"


#INTERNATIONAL_DEBUT = re.compile(r"\+")
FRANCAIS = re.compile(r"\+33\d{9}")
ALLEMAND = re.compile(r"\+49\d{10,11}")
FIXE = re.compile(r"\+33[1-5]\d{8}")
MOBILE = re.compile(r"\+33[67]\d{8}")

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

def question_2_4():
    fixes, mobiles, allemands, invalides = [], [], [], []
    for ligne in lignes_utiles(CARNET):
        m = re.fullmatch(r"([^;]+);(.*)", ligne)
        numero = m.group(2).strip() if m else ""
        # Le premier motif qui correspond décide du fichier.
        if FIXE.fullmatch(numero):
            fixes.append(ligne)
        elif MOBILE.fullmatch(numero):
            mobiles.append(ligne)
        elif ALLEMAND.fullmatch(numero):
            allemands.append(ligne)
        else:
            invalides.append(ligne)   # tout le reste (y compris lignes sans « ; »)
    ecrire("carnet_fixe.txt", fixes)
    ecrire("carnet_mobile.txt", mobiles)
    ecrire("carnet_allemand.txt", allemands)
    ecrire("carnet_invalide.txt", invalides)

question_2_4()
