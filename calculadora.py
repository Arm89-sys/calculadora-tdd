class CalculadoraCientifica:
    """Calculadora científica desarrollada bajo TDD sin librerías matemáticas."""

    EPSILON = 1e-7  # Precisión interna superior al umbral exigido (10^-3)

    def _valor_absoluto(self, x: float) -> float:
        return -x if x < 0 else x

    def sumar(self, a: float, b: float) -> float:
        return float(a + b)

    def restar(self, a: float, b: float) -> float:
        return float(a - b)

    def multiplicar(self, a: float, b: float) -> float:
        return float(a * b)

    def dividir(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("No es posible dividir entre cero.")
        return float(a / b)

    def raiz_cuadrada(self, x: float) -> float:
        """Aproximación de raíz cuadrada mediante método de Newton-Raphson."""
        if x < 0:
            raise ValueError("No existe raíz cuadrada real para números negativos.")
        if x == 0:
            return 0.0

        estimacion = x if x >= 1.0 else 1.0
        while True:
            cociente = self.dividir(x, estimacion)
            suma_est = self.sumar(estimacion, cociente)
            siguiente = self.multiplicar(0.5, suma_est)
            if self._valor_absoluto(self.restar(siguiente, estimacion)) < self.EPSILON:
                return siguiente
            estimacion = siguiente

    def exponencial(self, x: float) -> float:
        """Aproximación de e^x mediante serie de Taylor usando métodos internos."""
        es_negativo = x < 0
        exponente = self._valor_absoluto(x)

        resultado = 1.0
        termino = 1.0
        n = 1.0

        while termino > self.EPSILON:
            numerador = self.multiplicar(termino, exponente)
            termino = self.dividir(numerador, n)
            resultado = self.sumar(resultado, termino)
            n = self.sumar(n, 1.0)

        return self.dividir(1.0, resultado) if es_negativo else resultado
