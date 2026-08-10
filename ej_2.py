import math ## necesario en subclase elipse para calcular perimetro y el area##
class Rectangulo(ElementoGrafico): # subclase Rectangulo que herede de ElementoGrafico#
    def __init__(self, color_hex: str = "#000000", posicion_centro: Punto = None, nombre_capa: str = "Rectángulo", lado1: float = 1.0, lado2: float = 2.0):
        super().__init__(color_hex, posicion_centro, nombre_capa)
        self._lado_menor = min(lado1, lado2)
        self._lado_mayor = max(lado1, lado2)

    @property
    def lado_menor(self) -> float:
        return self._lado_menor

    @lado_menor.setter
    def lado_menor(self, valor: float):
        if valor > 0:
            self._lado_menor = valor

    @property
    def lado_mayor(self) -> float:
        return self._lado_mayor

    @lado_mayor.setter
    def lado_mayor(self, valor: float):
        if valor > 0:
            self._lado_mayor = valor

    def __str__(self) -> str:
        return f"{super().__str__()} -> Rectángulo [Lado Menor: {self._lado_menor}, Lado Mayor: {self._lado_mayor}]"

    def calcular_area(self) -> float:   #Agregue los métodos calcularArea() y calcularPerimetro().##
        return self._lado_menor * self._lado_mayor

    def calcular_perimetro(self) -> float:
        return 2 * (self._lado_menor + self._lado_mayor)

    def escalar(self, factor: float): ##Agregue el método escalar##
        if factor > 0:                               #si el factor es <= 0 la figura desaparece (área 0 #                                    
            self._lado_menor *= factor                # o da dimensiones negativas que no existen. Solo escalamos si es > 0.#
            self._lado_mayor *= factor
            
class Elipse(ElementoGrafico): ##Defina la subclase Elipse que herede de ElementoGrafico con los atributos radioMayor (R) y radioMenor (r).##
    def __init__(self, color_hex: str = "#000000", posicion_centro: Punto = None, nombre_capa: str = "Elipse", radio1: float = 1.0, radio2: float = 2.0):
        super().__init__(color_hex, posicion_centro, nombre_capa)

        self._radio_menor = min(radio1, radio2)
        self._radio_mayor = max(radio1, radio2)

    @property
    def radio_menor(self) -> float:
        return self._radio_menor

    @radio_menor.setter
    def radio_menor(self, valor: float):
        if valor > 0:
            self._radio_menor = valor

    @property
    def radio_mayor(self) -> float:
        return self._radio_mayor

    @radio_mayor.setter
    def radio_mayor(self, valor: float):
        if valor > 0:
            self._radio_mayor = valor

    def calcular_area(self) -> float:
        return math.pi * self._radio_mayor * self._radio_menor

    def calcular_perimetro(self) -> float:
        a = self._radio_mayor
        b = self._radio_menor
        return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))

    def escalar(self, factor: float):
        if factor > 0:
            self._radio_menor *= factor
            self._radio_mayor *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} -> Elipse [Radio Menor (r): {self._radio_menor}, Radio Mayor (R): {self._radio_mayor}]"
