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

---

## Entrée 2 - 2026-12-11 - Codé sans IA : ROYO Imanol

- **Ce que j'ai codé moi-même** : J'ai pu reprendre le projet de codage d'un jeu lors d'une semestre 3 a L'EIGSI ou les classes étaient relativement les mêmes.
- **Difficulté rencontrée et comment je l'ai résolue** : Pour vérifier que nos classes fonctionnent bien, on a regroupé plusieurs tests dans le fichier `tests.py`. Pour chaque classe (`Guerrier`, `Magicien`, `Archer` et `Monstre`), on crée un personnage, on appelle ses différentes méthodes (`attaquer`, `subir_degats`, `boire_potion`, etc.) et on vérifie avec des `if` que le résultat est bien celui attendu. S'il y a un souci, le programme affiche « KO » dans la console. On a fait attention à tester les cas un peu particuliers, comme les PV qui ne doivent pas passer en négatif, l'archer à court de flèches, les dégâts aléatoires des monstres ou le magicien sans mana.
D'ailleurs, en testant le magicien, on a eu un « KO » au début. On les a donc renommés en `KO1`, `KO2` et `KO3` pour repérer précisément d'où venait l'erreur. On s'est finalement rendu compte que le problème venait du test lui-même : comme Merlin commençait avec 12 de mana et qu'une attaque n'en coûte que 5, il lui en restait encore assez pour une deuxième boule de feu au moment où on voulait tester son coup de bâton. On a donc rajouté une attaque juste avant pour le vider de son mana, et le test est passé. Tant qu'aucun « KO » ne s'affiche à l'exécution, on sait que nos classes tiennent la route et qu'on peut passer à la suite.
Si on essaie de créer un objet directement avec `Personnage("Bob", 10)`, Python nous renvoie une erreur (`TypeError`). C'est tout simplement parce que `Personnage` est une classe abstraite : elle sert juste de modèle de base et contient la méthode `attaquer()` qui n'est pas encore codée dedans, donc on ne peut pas l'instancier directement — il faut forcément passer par une classe fille comme `Guerrier` ou `Magicien`. Pour réutiliser au maximum le code de cette classe parent, on profite d'abord de l'héritage pour ne pas avoir à recopier les méthodes communes comme `soigner()` ou les getters. Et quand une classe fille doit adapter un comportement, on utilise `super()` pour appeler la méthode du parent (par exemple dans `__init__`, `__str__`, `subir_degats()` ou `boire_potion()`) et on se contente d'y ajouter uniquement ce qui est spécifique au personnage.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
