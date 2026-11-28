"""Pruebas unitarias de temporada.py"""

import pytest

from calculos.temporada import (
    contar,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    resultados_temporada,
    con_victorias
)


def test_contar() -> None:
    """Comprueba los resultados en la
    funcion contar"""
    assert contar(["V", "D", "V"], "V") == 2
    assert contar(["V", "D", "V"], "E") == 0
    assert contar([], "V") == 0


def test_resultados_temporada() -> None:
    """Comprueba los resultados en la función
    resultados_temporada"""
    assert resultados_temporada([3, 1, 2], [1, 1, 4]) == ["V", "E", "D"]


def test_resultados_temporada_Error() -> None:
    """Comprobamos la excepcción en la función
    resultados_temporada"""
    with pytest.raises(ValueError):
        resultados_temporada([1, 2], [1])


def test_puntos_iterativa() -> None:
    """Comprobamos los resultados en la función
    puntos_iterativa"""
    assert puntos_iterativa(["V", "E", "D", "V"]) == 7
    assert puntos_iterativa([]) == 0


def test_puntos_recursiva() -> None:
    """Comprobamos los resultados en la función
        puntos_recursiva"""
    assert puntos_recursiva(["V", "E", "D", "V"]) == 7
    assert puntos_recursiva([]) == 0
    

def test_puntos_recursiva_error() -> None:
    """Comprobamos la excepción en la funcion
    puntos_recursiva"""
    resultados: list[str] = []
    for _ in range(5000):
        resultados.append("V")
    with pytest.raises(RecursionError):
        puntos_recursiva(resultados) 


def test_iterativa_y_recursiva_dan_lo_mismo() -> None:
    """Comprobamos que las funciones recursiva e 
    iterativa devuelven el mismo resultado"""
    resultados = ["V", "E", "D", "V", "V", "E"]
    assert puntos_iterativa(resultados) == puntos_recursiva(resultados)


def test_racha_victorias() -> None:
    """Comprobamos los resultados en la función
    racha_victorias"""
    assert racha_victorias(["V", "V", "D", "V", "V", "V"]) == 3
    assert racha_victorias(["D", "E"]) == 0
    assert racha_victorias([]) == 0
    

def test_con_victorias() -> None:
    """Comprobamos los resultados en la función
    con_victorias"""
    assert con_victorias(["D"], 2) == ["D", "V", "V"]


def test_con_victorias_no_cambia_la_lista_original() -> None:
    """Comprobamos que la función con_victorias
    NO cambia la lista original"""
    original = ["D", "E"]
    nueva = con_victorias(original, 3)
    assert nueva == ["D", "E", "V", "V", "V"]
    assert original == ["D", "E"]