""" Funcion para analizar los resultados de una temporada"""


def contar(resultados: list[str], buscado: str) -> int:
    """Devuelve el numero de aparaciones de buscado"""
    contador : int = 0
    for resultado in resultados:
        if resultado == buscado:
            contador += 1
    return contador


if __name__ == "__main__":
    assert contar(["V", "D", "V"], "V") == 2