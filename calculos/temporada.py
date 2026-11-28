"""Funciones para analizar los resultados de una temporada."""

from calculos.puntuacion import (
    VICTORIA,
    DERROTA,
    EMPATE,
    resultado_partida,
    puntos_partida
)


def contar(resultados: list[str], buscado: str) -> int:
    """Devuelve el número de apariciones de buscado."""
    contador: int = 0
    for resultado in resultados:
        if resultado == buscado:
            contador += 1
    return contador


def resultados_temporada(favor: list[int], contra: list[int]) -> list[str]:
    """Devuelve los resultados de todas las jornadas.

    Lanza ValueError si las listas tienen distinta longitud.
    """
    if len(favor) != len(contra):
        raise ValueError("Las listas tienen distinta longitud.")
    resultados: list[str] = []
    for i in range(len(favor)):
        resultado: str = resultado_partida(favor[i], contra[i])
        resultados.append(resultado)
    return resultados


def puntos_iterativa(resultados: list[str]) -> int:
    """Devuelve los puntos totales de la temporada de forma iterativa."""
    puntos: int = 0
    for resultado in resultados:
        puntos_obtenidos: int = puntos_partida(resultado)
        puntos += puntos_obtenidos
    return puntos


def puntos_recursiva(resultados: list[str], desde: int = 0) -> int:
    """Devuelve los puntos totales de la temporada de forma recursiva."""
    if desde == len(resultados):
        return 0

    puntos: int = puntos_partida(resultados[desde])
    return puntos + puntos_recursiva(resultados, desde + 1)


def racha_victorias(resultados: list[str]) -> int:
    """Devuelve la mayor racha de victorias consecutivas."""
    racha_actual: int = 0
    mejor_racha: int = 0
    for resultado in resultados:
        if resultado == VICTORIA:
            racha_actual += 1
        if racha_actual > mejor_racha:
            mejor_racha = racha_actual
        if resultado == DERROTA or resultado == EMPATE:
            racha_actual = 0
    return mejor_racha


def con_victorias(resultados: list[str], jornadas: int) -> list[str]:
    """Devuelve una nueva lista añadiendo las victorias indicadas."""
    for i in range(jornadas):
        resultados = resultados + [VICTORIA]
        # resultados.append(VICTORIA)
    return resultados


if __name__ == "__main__":
    assert contar(["V", "D", "V"], "V") == 2
    assert resultados_temporada([3, 1, 2], [1, 1, 4]) == ["V", "E", "D"]
    assert puntos_iterativa(["V", "E", "D", "V"]) == 7
    assert puntos_recursiva(["V", "E", "D", "V"]) == 7
    assert racha_victorias(["V", "V", "D", "V", "V", "V"]) == 3
    assert con_victorias(["D"], 2) == ["D", "V", "V"]
