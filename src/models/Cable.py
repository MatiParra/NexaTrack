from __future__ import annotations


class Cable:
    def __init__(self, numero: str, seccion: str, origen: str, destino: str):
        self.numero = numero
        self.seccion = seccion
        self.origen = origen
        self.destino = destino
        self.extremos = {origen, destino}
        self.apariciones = {origen}
        self.errores = []


    def fusionar(self, cableDuplicado: Cable):
        self.apariciones.update(cableDuplicado.apariciones)


        if (self.extremos != cableDuplicado.extremos):
            self.errores.append(f"El cable {self.numero} tiene extremos diferentes: {self.extremos} y {cableDuplicado.extremos}")

        if (self.seccion != cableDuplicado.seccion):
            self.errores.append(f"El cable {self.numero} tiene secciones diferentes: {self.seccion} y {cableDuplicado.seccion}")


    def validarCierre(self) -> bool:
        if (self.extremos != self.apariciones):
            if(len(self.apariciones) == 1):
                self.errores.append(f"El cable {self.numero} tiene una sola punta: {self.apariciones}, chequear en {self.extremos}")
                return False

            elif(len(self.apariciones) > 2):
                self.errores.append(f"El cable {self.numero} tiene mas de dos puntas: {self.apariciones}")
                return False

        else:
            return True