from models.cable import Cable


class Tablero:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.cables: list[Cable] = []
        self.coordX: int = 0
        self.coordY: int = 0