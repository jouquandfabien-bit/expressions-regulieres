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


def question_1_3():
    print("--- Efectif dans chaque classe ---")
    effectifs = Counter(classe for _, _, classe, _ in lire_eleves())
    for classe in sorted(effectifs):
        print(f"{classe} : {effectifs[classe]}")


question_1_3()
