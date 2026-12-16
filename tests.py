"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from monstre import Monstre, creer_monstre
from labyrinthe import Labyrinthe, MUR, VIDE
from jeu import combat, entrer_case

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO1")
merlin.attaquer()  # plus assez de mana : coup de bâton
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO2")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO3")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
print("avec Robin (Archer)")
robin = Archer("Robin", 40, 1.0, 1)  # dextérité à 1.0 pour être sûr de toucher
if robin.attaquer() != 10:           # tir réussi
    print("KO1")
if robin.get_fleches() != 0:         # la flèche a bien été consommée
    print("KO2")
if robin.attaquer() != 2:            # plus de flèches : coup de dague
    print("KO3")
if "[0 flèches]" not in str(robin):  # vérification de l'affichage
    print("KO4")

print("avec le Gobelin (Monstre)")
gobelin = creer_monstre("G")         # Gobelin : 10 PV, 1 à 4 dégâts
if gobelin.get_pv() != 10 or gobelin.get_degats_max() != 4:
    print("KO1")
degats = gobelin.attaquer()
if not (1 <= degats <= 4):           # dégâts bien dans l'intervalle [1, 4]
    print("KO2")
gobelin.subir_degats(20)
if gobelin.get_pv() != 0:            # pas de PV négatifs
    print("KO3")

print("avec Labyrinthe (niveau1)")
lab = Labyrinthe("niveaux/niveau1.txt")
depart = lab.get_depart()

if lab.get_case(depart[0], depart[1]) != VIDE:   # "H" doit avoir été remplacé par "."
    print("KO1")
if lab.get_case(-1, 0) != MUR or lab.get_case(999, 999) != MUR:   # hors grille = mur
    print("KO2")

lab.decrire(depart)    # doit afficher les directions libres autour du départ
lab.afficher(depart)   # doit afficher toute la carte en couleur avec @ en vert

print("avec jeu.py (combat et entrer_case)")
heros = Guerrier("Conan", 40, 6)
gobelin = creer_monstre("G")

# Test d'un combat : Conan doit gagner contre un Gobelin
if not combat(heros, gobelin):
    print("KO1")
if gobelin.get_pv() != 0:
    print("KO2")

# Test d'entrée dans un mur (case (0, 0) est un '#')
lab = Labyrinthe("niveaux/niveau1.txt")
if entrer_case(heros, lab, (0, 0)) is not False:
    print("KO3")

# Test d'entrée dans une case vide (la case de départ est devenue '.')
if entrer_case(heros, lab, lab.get_depart()) is not True:
    print("KO4")

# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")
