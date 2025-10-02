class mascotas:
    def __init__(self,nombre:str,edad:int,especie:str):
        self._nombre:str = nombre
        self._edad:int = edad
        self._especie:str = especie

    @staticmethod
    def emitirsonido(sonido):
        print(sonido)
    
    @property
    def nombre(self):
        return self.nombre

    @property
    def edad(self):
        return self.edad
    
    @property
    def especies(self):
        return self.especies



class PERRO:
    def __init__(self):
        self._historial_de_vacunas:list[dict]=[]

    @staticmethod
    def emitirsonido(sonido):
        print(sonido)


class gato:
    def __init__(self):
        self._registro_de_esterilizacion:str=""

    @property
    def nombre(self):
        return self.nombre
    
    @property
    def registro_de_esterilizacion(self):
        return self._registro_de_esterilizacion

class ave:
    def __init__(self):
        self._control_de_vuelo:list[dict]=[]
        self._jaula:str=""

    @staticmethod
    def emitirsonido(sonido):
        print(sonido)

    @property
    def control_de_vuelo(self):
        return self._control_de_vuelo
    
    @property
    def jaula(self):
        return self._jaula