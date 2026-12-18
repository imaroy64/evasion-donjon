# L'Évasion du Donjon

Projet de Imanol ROYO (A) et Thomas GADEAUD (B) - TD13-16 Structures de données & Algorithmique, EIGSI
implication  Gadeaud Thomas 50% Royo Imanol 50%
## Le jeu


L'Évasion du Donjon est un jeu en console dont le but est de guider un héros à travers un labyrinthe jusqu'à la sortie, tout en utilisant des potions et en survivant aux combats. Le joueur peut incarner un Guerrier, un Archer ou un Magicien pour affronter les monstres du donjon : Gobelins, Squelettes et Dragons. Le projet inclut également un agent autonome (un Guerrier) capable d'analyser la carte pour trouver tout seul le plus court chemin — ou un chemin sûr — jusqu'à la sortie.
## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

(À COMPLÉTER : une ligne par fichier, à quoi il sert)

## Reponse question 5.6
L'agent meurt à chaque fois dans le niveau 2 car il prend en compte seulement le plus court sans prendre en compte les monstres et les degats qu'ils infligent sur son passage

