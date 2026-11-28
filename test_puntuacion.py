"""Pruebas unitarias del módulo puntuacion."""


import pytest


from calculos.puntuacion import (
    resultado_partida,
    puntos_partida,
    porcentaje,
    victorias_necesarias,
)


def test_resultado() -> None:
    """Comprueba los tres posibles resultados de una partida."""
    assert resultado_partida(3, 1) == "V"
    assert resultado_partida(2, 2) == "E"
    assert resultado_partida(1, 3) == "D"


def test_resultado_error() -> None:
    """Comprueba que los goles negativos lanzan ValueError."""
    with pytest.raises(ValueError):
        resultado_partida(-1, 0)

    with pytest.raises(ValueError):
        resultado_partida(0, -1)


def test_puntos_partida() -> None:
    """Comprueba los puntos obtenidos según el resultado."""
    assert puntos_partida("V") == 3
    assert puntos_partida("E") == 1
    assert puntos_partida("D") == 0


def test_puntos_partida_error() -> None:
    """Comprueba que un resultado no válido lanza un ValueError."""
    with pytest.raises(ValueError):
        puntos_partida("X")


def test_porcentaje() -> None:
    """Comprueba el cálculo y el redondeo del porcentaje."""
    assert porcentaje(1, 3) == 33.3
    assert porcentaje(1, 2) == 50.0
    assert porcentaje(0, 5) == 0.0
    assert porcentaje(5, 5) == 100.0


def test_porcentaje_error() -> None:
    """Comprueba que un total no positivo lanza ValueError."""
    with pytest.raises(ValueError):
        porcentaje(5, 0)

    with pytest.raises(ValueError):
        porcentaje(5, -1)


def test_victorias_necesarias() -> None:
    """Comprueba las victorias necesarias para alcanzar el objetivo."""
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(21, 30) == 3
    assert victorias_necesarias(29, 30) == 1


def test_objetivo_alcanzado() -> None:
    """Comprueba que no se necesitan victorias al alcanzar el objetivo."""
    assert victorias_necesarias(30, 30) == 0
    assert victorias_necesarias(35, 30) == 0
