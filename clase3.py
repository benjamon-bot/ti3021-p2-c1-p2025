class Mascota:
    def __init__(self, nombre: str, edad: int, especie: str):
        self._nombre = nombre
        self._edad = edad
        self._especie = especie

    def emitir_sonido(self):
        print("Sonido genérico de mascota")

    @property
    def nombre(self):
        return self._nombre

    @property
    def edad(self):
        return self._edad

    @property
    def especie(self):
        return self._especie


class Perro(Mascota):
    def __init__(self, nombre: str, edad: int, especie: str):
        super().__init__(nombre, edad, especie)
        self._historial_de_vacunas = []

    def emitir_sonido(self):
        print("Guau Guau!")

    def agregar_vacuna(self, vacuna: dict):
        self._historial_de_vacunas(vacuna)

    def obtener_historial_vacunas(self):
        return self._historial_de_vacunas


class Gato(Mascota):
    def __init__(self, nombre: str, edad: int, especie: str):
        super().__init__(nombre, edad, especie)
        self._registro_de_esterilizacion = ""

    def emitir_sonido(self):
        print("Miau!")

    @property
    def registro_de_esterilizacion(self):
        return self._registro_de_esterilizacion

    @registro_de_esterilizacion
    def registro_de_esterilizacion(self, registro: str):
        self._registro_de_esterilizacion = registro


class Ave(Mascota):
    def __init__(self, nombre: str, edad: int, especie: str):
        super().__init__(nombre, edad, especie)
        self._control_de_vuelo = []
        self._jaula = ""

    def emitir_sonido(self):
        print("Pío Pío!")

    @property
    def control_de_vuelo(self):
        return self._control_de_vuelo

    def agregar_control_vuelo(self, control: dict):
        self._control_de_vuelo.append(control)

    @property
    def jaula(self):
        return self._jaula

    @jaula.setter
    def jaula(self, jaula: str):
        self._jaula = jaula