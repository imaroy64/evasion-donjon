from personnage import Personnage

class Guerrier(Personnage):

    def __init__(self, nom: str, pv: int, force: int, armure: int = 2) -> None:
        super().__init__(nom, pv)       # le parent s'occupe du nom et des PV
        self._force: int = force
        self._armure: int = armure

    def get_force(self) -> int:
        return self._force

    def get_armure(self) -> int:
        return self._armure

    def attaquer(self) -> int:
        return self._force

    def subir_degats(self, degats: int) -> None:
        degats_reduits = max(0, degats - self._armure)
        super().subir_degats(degats_reduits)

