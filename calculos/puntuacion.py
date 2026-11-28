""" FUNCIONES PARA ANALIZAR LA PUNTUACIÓN"""
import math
from typing import Final

VICTORIA: Final[str] = "V"
EMPATE: Final[str] = "E"
DERROTA: Final[str] = "D"
PUNTOS_VICTORIA: Final[int] = 3
PUNTOS_EMPATE: Final[int] = 1
PUNTOS_DERROTA: Final[int] = 0


def resultado_partida(favor: int, contra: int) -> str:
    """Devuelve las constantes  V, D o R según
    los resultados o ValueError si favor o
    contra son negativos"""
    if favor < 0 or contra < 0:
        raise ValueError("Los goles no pueden ser negativos")
    if favor > contra:
        return VICTORIA
    elif contra > favor:
        return DERROTA
    else:
        return EMPATE


def puntos_partida(resultado: str) -> int:
    """Devuelve las constantes relacionadas con los puntos
    correspondientes según las constantes de resultado"""
    if resultado not in {VICTORIA, DERROTA, EMPATE}:
        raise ValueError("No es un resultado")
    if resultado == VICTORIA:
        return PUNTOS_VICTORIA
    elif resultado == DERROTA:
        return PUNTOS_DERROTA
    else:
        return PUNTOS_EMPATE


def porcentaje(parte: int, total: int) -> float:
    """Devuelve que porcentaje es parte de total
    redondeado a un decimal y que lance error
    total no es mayor que 0"""
    if total <= 0:
        raise ValueError("Total debe ser mayor que 0")

    resultado = round(parte / total * 100, 1)
    return resultado


def victorias_necesarias(puntos: int, objetivo: int) -> int:
    """Devuelve el número de victorias faltan para
    Conseguir el objetivo"""
    if puntos >= objetivo:
        return 0

    faltan = math.ceil((objetivo-puntos)/3)
    return faltan


if __name__ == "__main__":
    # ASSERTS DE RESULTADO PARTIDA
    assert resultado_partida(3, 1) == VICTORIA
    assert resultado_partida(1, 1) == EMPATE
    assert resultado_partida(1, 2) == DERROTA
    try:
        resultado_partida(-1, 0)
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
    # ASSERTS DE PUNTOS PARTIDA
    assert puntos_partida(EMPATE) == PUNTOS_EMPATE
    assert puntos_partida(VICTORIA) == PUNTOS_VICTORIA
    assert puntos_partida(DERROTA) == PUNTOS_DERROTA
    try:
        puntos_partida("X")
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
    # ASSERTS DE PORCENTAJE
    assert porcentaje(1, 3) == 33.3
    try:
        porcentaje(5, 0)
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
    # ASSERTS DE VICTORIAS NECESARIAS
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(25, 25) == 0
    assert victorias_necesarias(30, 28) == 0
