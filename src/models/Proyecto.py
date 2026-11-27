
from models.Cable import Cable
from models.Tablero import Tablero


class Proyecto:
    def __init__(self):
        self.tableros: dict[str, Tablero] = {}
        self.cables: dict[str, Cable] = {}