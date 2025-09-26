class mascotas:
    def __init__(self,nombre:str,edad:int,especie:str):
        self._nombre:str = nombre
        self._edad:int = edad
        self._especie:str = especie


class PERRO:
    def __init__(self):
        self._historial_de_vacunas:list[dict]=[]


class gato:
    def __init__(self):
        self._registro_de_esterilizacion:str=""

class ave:
    def __init__(self):
        self._control_de_vuelo:list[dict]=[]
        self._jaula:str=""
