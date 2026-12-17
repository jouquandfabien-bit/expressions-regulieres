import re
from collections import Counter

DOSSIER = "ressources/"
CONTACTS = DOSSIER + "contacts.txt"
RENDEZ_VOUS = DOSSIER + "rendez_vous.txt"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
DOMAINE = re.compile(r"@([a-zA-Z0-9.-]+)")
ANCIEN_DOMAINE = re.compile(r"@etu\.example\.org(?![\w.-])")

def lignes_utiles(chemin):
    """Génère les lignes non vides, sans le \\n final."""
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne:
                yield ligne


def emails_valides(chemin=CONTACTS):
    """Liste des adresses valides (champ entier) trouvées dans le fichier."""
    res = []
    for ligne in lignes_utiles(chemin):
        for champ in ligne.split(";"):
            champ = champ.strip()
            if EMAIL.fullmatch(champ):
                res.append(champ)
    return res

def ecrire(chemin, lignes):
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        for ligne in lignes:
            f.write(ligne + "\n")
    print(f"{chemin} : {len(lignes)} ligne(s)")

def question_3_3():
    res = []
    for ligne in lignes_utiles(CONTACTS):
        if ANCIEN_DOMAINE.search(ligne):
            res.append(ANCIEN_DOMAINE.sub("@example.org", ligne))
    ecrire("contacts_migres.txt", res)

question_3_3()
