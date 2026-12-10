import re
from collections import Counter
 
FICHIER = "ressources/nom_eleve.txt"
 
# Un groupe de capture par champ : ([^;]+) = tout sauf un point-virgule.
# Le dernier champ (Options) peut être vide, d'où (.*).
MOTIF_ELEVE = re.compile(r"([^;]+);([^;]+);([^;]+);(.*)")
 
 
def lire_eleves(chemin=FICHIER):
    """Génère (prenom, nom, classe, options) pour chaque ligne valide."""
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()          # retire le \n final
            if not ligne:                  # ignore les lignes vides
                continue
            m = MOTIF_ELEVE.fullmatch(ligne)
            if not m:                      # ligne mal formée : on l'ignore
                continue
            prenom, nom, classe, options = (g.strip() for g in m.groups())
            if classe.lower() == "classe":  # ligne d'en-tête éventuelle
                continue
            yield prenom, nom, classe, options


def question_1_4():
    print("--- eleve triée par effectif décroissant ---")
    compteur = Counter()
    for _, _, _, options in lire_eleves():
        for option in options.split(","):
            option = option.strip()
            if option:                     # ignore les champs vides
                compteur[option] += 1
    for option, nb in compteur.most_common():   # tri décroissant
        print(f"{option} : {nb}")


question_1_4()
