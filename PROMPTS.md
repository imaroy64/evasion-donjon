# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Imanol ROYO (A) - Thomas GADEAUD (B)
Outil(s) d'IA utilisé(s) : (ex. Copilot, Claude, ChatGPT... dans VS Code ou dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? J'ai Gemini directement dans VS Code je lui ai envoyé le texte présent dans README.md pour pas qu'il fasse le travail à notre place et juste qu'il nous aide . Je reproduis cette action à chaque conversation .

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-11 - Aide pour la classe archer (auteur : Thomas )

- **Objectif** : Savoir par où commencer pour coder 
- **Prompt** (copier le prompt exact) :
  ``je suis en POO et je dois complter une classe dite archer à partir d'une classe mère Personnage peux tu me guider par ou commencer`
  ...
  ```
- **Résultat** : Il m'a dit de regarder la classe guerrier pour faire pareil concernant la struture car mon camarade avait déjà fait archer . Il m'a dit de commencer par init 
- **Gardé / rejeté** :j'ai gardé le fait de commencer par init car il faut le faire , j'ai également gardé le fait qu'il fallait ecrire ses attributs et méthodes .
-
- **Appris** : J'ai compris le cheminement à effectuer pour compléter le code de ma classe .

## Entrée 1 - 2026-12-11 - Aide pour les tests de la  classe archer et monstre (auteur : Thomas )
**Objectif** : Savoir si on peut utiliser la meme logique que les tests fournis pour créer les tests pour archer et monstre.
**Prompt** (copier le prompt exact) :
je suis à la partie sur les tests on doit crée un test pour monstre et archer .Je peux refaire le meme raisonnement que les test deja fourni ?
**Résultat** : L'IA valide notre hypothèse comme quoi nous pouvons réutiliser la meme logique pour nos tests mais que nous devons faire attention car archer et monstre attaquent avec une partie d'aléatoire (random).
**Gardé / rejeté** :Nous avons donc gardé la meme logique pour creer nos 2 tests et pour la partie aléatoire on s'est servi de plusieurs valeurs (12 et 2).
**Appris** L'ia a confirmé ce que l'on penser faire pour les tests 


Entrée 3 - 2026-12-14 - Explication du jalon 1 de Labyrinthe (auteur : A ou B)
Objectif : Comprendre le code déjà présent dans labyrinthe.py pour le jalon 1.
Prompt : explique ce qui a ete complete dans le jalon 1 de labyrinthe
Résultat : L'IA a expliqué le rôle des constantes, du chargement de la grille dans __init__, de la gestion des bords dans get_case, et de l'affichage dans decrire et afficher.

Entrée 4 - 2026-12-16 - Présentation du jeu pour le README (auteur :  ou B)
Objectif : Rédiger 2 ou 3 phrases de présentation du jeu pour la section ## Le jeu de README.md.
Prompt : en prenant en compte les elements du jeu le but les heros les monstres l'agent fais moi 2 ou 3 phrases de presentation
Résultat : L'IA a proposé un texte de 3 phrases résumant le but du jeu, les trois classes de héros, les monstres du bestiaire et le rôle de l'agent autonome.
Gardé / rejeté : la premiere phrase de presentation car c'etait un bon resumé et la suite j'ai ecris seul en m'inspirant
appris: rien seulement une confirmation  

Entrée 5 - 2026-12-16 - Explication de jeu.py (auteur : A ou B)
Objectif : Comprendre le code déjà présent dans jeu.py et voir ce qu'il reste à faire.
Prompt : dans le fichier jeu.py il y a les regles du jeu peux tu m'expliquer le code deja en place puis m'aider pour commencer à le completer
Résultat : L'IA a expliqué combat et entrer_case, signalé que il fallait commencer par expliqué le cheminement d'un combat et m'a donné un debut de code  , et proposé de continuer avec choisir_heros dans main.py.
Gardé / rejeté : j'ai gardé sa proposition de debut de code et nous l'avons codé avec ca .
Entrée 6 - 2026-12-16 - Vérification de voisins dans Labyrinthe (auteur : A ou B)
Objectif : Commencer le jalon 2 avec la méthode voisins de labyrinthe.py.
Prompt : je suis au jalon 2 il faut commencer à completer voisin dans la classe labyrinthe peux tu m'aider
Résultat : L'IA a constaté que voisins était déjà  pré-complétée dans labyrinthe.py, en a expliqué le fonctionnement ligne par ligne, a proposé un chemin pour commencer à le coder 

Appris : j'ai appris à me servir des tuples car je ne les maitrise pas vraiment bien 

Entrée 7 - 2026-12-16 - Démarrage de Agent avec plus_court_chemin (auteur : A ou B)
Objectif : Commencer à compléter la classe Agent dans agent.py.
Prompt : pour la classe agent tu peux m'aider
Résultat : L'IA a fait le point sur les méthodes déjà faites (construire_arbre, chercher_sortie) et donné les étapes et une piste pour écrire plus_court_chemin.
gardé: nous avons gardé tout ce qu'elle a dit et on s'est aidé d'une autre ia pour nous aider car cela commence à se complexifier 
Appris: Nous avons appris à codé avec des tuples et à coder cette classe en nous servant de la structure 


Entrée 8 - 2026-12-16 - Piste pour suivre dans Agent (auteur : A ou B)
Objectif : Compléter la méthode suivre dans agent.py après avoir fini plus_court_chemin.
Prompt : Nous avons reussi à coder plus court chemin et chercher sortie peux tu nous aider pour la suite toujours dans la classe agent
Résultat : L'IA a validé plus_court_chemin et proposé les étapes pour écrire suivre (cas du chemin vide, entrer_case, test est_vivant(), afficher, time.sleep, arrêt sur SORTIE).
Gardé / rejeté : Nous avons gardé les etapes proposées par l'ia pour coder suivre 
Vérifié : elle a validé notre fonction chercher et plus court chemin
Appris : j'ai compris le bon cheminement à avoir 

Entrée 9 - 2026-12-16 - Calcul des pertes de PV au pire dans Agent (auteur : A ou B)
Objectif : Comprendre et vérifier les méthodes de calcul de risques de l'étape 6 (pertes_au_pire et pv_au_pire) dans agent.py afin de préparer l'évaluation du chemin sûr.
Prompt : tu peux m'aider pour la partie perte pv de l'agent et fais un bilan plus long pour cette entrée a la fin
Résultat : L'IA a constaté que pertes_au_pire et pv_au_pire étaient déjà implémentées dans agent.py et a détaillé leur fonctionnement. Pour pertes_au_pire, elle a expliqué le calcul du nombre de coups avec math.ceil(pv_monstre / force), le fait que le monstre ne riposte que (tours - 1) fois puisque le guerrier attaque en premier, la réduction par l'armure bornée à 0 avec max(0, degats_max - armure), ainsi que l'exemple chiffré contre le Dragon (35 PV perdus). Pour pv_au_pire, elle a montré comment la fonction simule le parcours sans modifier le héros ni la grille : soustraction des pertes contre chaque monstre avec arrêt anticipé à 0 si pv <= 0, et gain de 15 PV borné à pv_max sur les potions via min(pv + 15, pv_max). Enfin, elle a indiqué le test correspondant à décommenter dans tests.py.
Gardé / rejeté : j'ai gardé ses explications pour compléter le code sans rien enlevé
Vérifié :
Appris :J'ai appris à coder un agent "intelligent" qui prend en compte les risques 

## Entrée 2 - 2026-12-11 - Codé sans IA : ROYO Imanol

- **Ce que j'ai codé moi-même** : J'ai pu reprendre le projet de codage d'un jeu lors d'une semestre 3 a L'EIGSI ou les classes étaient relativement les mêmes.
- **Difficulté rencontrée et comment je l'ai résolue** : Pour vérifier que nos classes fonctionnent bien, on a regroupé plusieurs tests dans le fichier `tests.py`. Pour chaque classe (`Guerrier`, `Magicien`, `Archer` et `Monstre`), on crée un personnage, on appelle ses différentes méthodes (`attaquer`, `subir_degats`, `boire_potion`, etc.) et on vérifie avec des `if` que le résultat est bien celui attendu. S'il y a un souci, le programme affiche « KO » dans la console. On a fait attention à tester les cas un peu particuliers, comme les PV qui ne doivent pas passer en négatif, l'archer à court de flèches, les dégâts aléatoires des monstres ou le magicien sans mana.
D'ailleurs, en testant le magicien, on a eu un « KO » au début. On les a donc renommés en `KO1`, `KO2` et `KO3` pour repérer précisément d'où venait l'erreur. On s'est finalement rendu compte que le problème venait du test lui-même : comme Merlin commençait avec 12 de mana et qu'une attaque n'en coûte que 5, il lui en restait encore assez pour une deuxième boule de feu au moment où on voulait tester son coup de bâton. On a donc rajouté une attaque juste avant pour le vider de son mana, et le test est passé. Tant qu'aucun « KO » ne s'affiche à l'exécution, on sait que nos classes tiennent la route et qu'on peut passer à la suite.
Pour le labyrinthe, on a complété la classe `Labyrinthe` dans `labyrinthe.py` afin de charger la carte depuis un fichier texte sous forme de grille, repérer la case de départ `"H"` pour mémoriser sa position puis la remplacer par un couloir `"."`, et coder les méthodes demandées : `get_case()` (qui renvoie un mur si on sort de la grille), `vider_case()`, `decrire()` pour indiquer les passages possibles autour du héros, et `afficher()` pour montrer toute la carte en couleur grâce à `colorama`. On a ensuite ajouté un bloc de test dans `tests.py` avec `niveau1.txt` pour vérifier le comportement de la grille et l'affichage dans le terminal. En lançant les tests, on a eu une erreur `FileNotFoundError` parce que le dossier `niveaux` était placé à côté du dossier `evasion-donjon` dans notre workspace VS Code au lieu d'être à l'intérieur. Une fois le dossier remis au bon endroit, tout s'est lancé sans problème et le labyrinthe s'est affiché correctement.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
elle nous a permis de gagner énormément de temps par exemple pour démarrer la classe Archer pour debugger certains code issus de nos travaux de l'année précédentes . Elle nous a aussi permis de comprendre le code deja présent dans les fichiers labyrinthe et jeu et elle nous a aidé à commencer à les compléter .

- Ce qu'elle a mal fait / ce qu'on a dû corriger :
nous avons du corriger nous meme une erreur sur le mana dans le test du Magicien , nous avons du adapter ses reponses aux exigences du projet et du code .

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
Dans le jalon 2 nous nous sommes davantage servi de l'ia car la partie nous semblait plus difficile au vu de nos compétences. Elle nous a aidé à savoir par quoi commencer pour compléter les codes à chaque fois et elle nous disait apres coup si ce que l'on avait codé était juste. c'etait un moyen de faire une autoévaluation. Dans la classe agent elle nous a aidé à chaque fonction pour nous aiguiller car nous étions un peu perdu . En bilan elle nous a pas mal aidé et nous a fait gagner beaucoup de temsp et nous a appris pas mal de choses . 
Aores coup on lui a demandé de nous expliquer plein de choses sur les codes deja fournis pour une comprehension optimale .
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
Nous avons fais quelques modification sur les codes fournis dans les test mais globalement elle a plutot bien répondu à nos attentes sans faire le projet c'etait plutot un support .