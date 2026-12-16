import os

from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()   # pour que les couleurs marchent dans le terminal Windows

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}


class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé ailleurs
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []
        with open(chemin_fichier, encoding="utf-8") as fichier:
            for ligne in fichier:
                if ligne.strip() != "":                          # on ignore les lignes vides
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne = une liste de caractères
        self._depart: tuple[int, int] = (0, 0)
        for l in range(len(self._grille)):
            for c in range(len(self._grille[l])):
                if self._grille[l][c] == DEPART:
                    self._depart = (l, c)
                    self._grille[l][c] = VIDE

    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        """Le contenu de la case (l, c). En dehors de la grille : on fait comme si c'était un mur."""
        if 0 <= l < len(self._grille) and 0 <= c < len(self._grille[l]):
            return self._grille[l][c]
        return MUR

    def vider_case(self, l: int, c: int) -> None:
        """La case devient un couloir (monstre vaincu, potion bue)."""
        if 0 <= l < len(self._grille) and 0 <= c < len(self._grille[l]):
            self._grille[l][c] = VIDE

    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        l, c = position
        passages: list[str] = []
        for nom, dl, dc in DIRECTIONS.values():
            if self.get_case(l + dl, c + dc) != MUR:
                passages.append(nom)
        print("Les passages possibles sont : " + ", ".join(passages))

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        for l in range(len(self._grille)):
            ligne_affichee = ""
            for c in range(len(self._grille[l])):
                if (l, c) == position_heros:
                    ligne_affichee += Fore.GREEN + "@" + Style.RESET_ALL
                else:
                    case = self._grille[l][c]
                    if case in ("G", "K", "D"):
                        ligne_affichee += Fore.RED + case + Style.RESET_ALL
                    elif case == POTION:
                        ligne_affichee += Fore.MAGENTA + case + Style.RESET_ALL
                    elif case == SORTIE:
                        ligne_affichee += Fore.YELLOW + case + Style.RESET_ALL
                    elif case == MUR:
                        ligne_affichee += Style.DIM + case + Style.RESET_ALL
                    else:
                        ligne_affichee += case
            print(ligne_affichee)

    # ---------------- Jalon 2 ----------------

# ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        l, c = position
        resultat: list[tuple[int, int]] = []
        for _, dl, dc in DIRECTIONS.values():
            nl, nc = l + dl, c + dc
            if self.get_case(nl, nc) != MUR:
                resultat.append((nl, nc))
        return resultat