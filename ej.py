class carro:
    def __init__(self,modelo:str, color:str):
        self.__modelo: str = modelo
        self.__color:str=color

        @classmethod
        def mercedes_benz(cls):
            return cls ("mercedes benz")