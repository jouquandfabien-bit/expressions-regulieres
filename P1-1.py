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
 
 
def question_1_1():
    """1.1 - Prénoms des élèves ayant l'option latin."""
    print("--- Élèves en latin ---")
    for prenom, nom, classe, options in lire_eleves():
        # \b évite de matcher « latinisme », « paralatin », etc.
        if re.search(r"\blatin\b", options, re.IGNORECASE):
            print(prenom)
 
question_1_1()
