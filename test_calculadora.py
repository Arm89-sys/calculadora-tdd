import math
import pytest
from src.calculadora import CalculadoraCientifica


@pytest.fixture
def calc():
    return CalculadoraCientifica()


# --- Ciclo 1: Suma y Resta de números reales ---
def test_sumar_numeros_reales(calc):
    assert calc.sumar(4.5, 3.2) == pytest.approx(7.7)
    assert calc.sumar(-5.0, 2.5) == pytest.approx(-2.5)


def test_restar_numeros_reales(calc):
    assert calc.restar(10.0, 3.5) == pytest.approx(6.5)
    assert calc.restar(-2.0, -4.0) == pytest.approx(2.0)


# --- Ciclo 2: Multiplicación y División de números reales ---
def test_multiplicar_numeros_reales(calc):
    assert calc.multiplicar(3.5, 2.0) == pytest.approx(7.0)
    assert calc.multiplicar(-4.0, 0.0) == pytest.approx(0.0)


def test_dividir_numeros_reales(calc):
    assert calc.dividir(9.0, 2.0) == pytest.approx(4.5)
    with pytest.raises(ZeroDivisionError):
        calc.dividir(10.0, 0.0)


# --- Ciclo 3: Raíz Cuadrada (Precisión superior a 10^-3) ---
def test_raiz_cuadrada_precision(calc):
    assert calc.raiz_cuadrada(25.0) == pytest.approx(5.0, abs=1e-4)
    assert calc.raiz_cuadrada(2.0) == pytest.approx(math.sqrt(2.0), abs=1e-4)
    assert calc.raiz_cuadrada(0.0) == pytest.approx(0.0, abs=1e-4)
    with pytest.raises(ValueError):
        calc.raiz_cuadrada(-9.0)


# --- Ciclo 4: Función Exponencial base e (Precisión superior a 10^-3) ---
def test_exponencial_base_e_precision(calc):
    assert calc.exponencial(0.0) == pytest.approx(1.0, abs=1e-4)
    assert calc.exponencial(1.0) == pytest.approx(math.exp(1.0), abs=1e-4)
    assert calc.exponencial(-2.0) == pytest.approx(math.exp(-2.0), abs=1e-4)
