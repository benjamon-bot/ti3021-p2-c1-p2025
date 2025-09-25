class cliente:
    def __init__(self, nombre: str, rut:str ,edad: int):
        self.__nombre:str = nombre
        self.__rut:str = rut
        self.__edad: int=edad

@property
def nombre(self):
    return self.__nombre

cliente1:cliente =cliente(
    nombre="felipe villaroel",
    rut="21789567-k",
    edad=21
)
