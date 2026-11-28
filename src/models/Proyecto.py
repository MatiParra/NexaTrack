from models.cable import Cable
from models.tablero import Tablero


class Proyecto:
    def __init__(self):
        self.tableros: dict[str, Tablero] = {}
        self.cables: dict[str, Cable] = {}