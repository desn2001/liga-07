"""Este es el MAIN de la aplicación, aquí mostraremos el Menu 
que llamará a las funciones que se han hecho en puntuacion.py
y temporada.py"""

#IMPORTS NECESARIOS
from typing import Final

from calculos.puntuacion import (
    DERROTA,
    EMPATE,
    VICTORIA,
    porcentaje,
    puntos_partida,
    victorias_necesarias,
)
from calculos.temporada import (
    con_victorias,
    contar,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    resultados_temporada,
)

from entrada import pedir_entero

#DATOS DE EJEMPLO DEL PDF
CODIGO_EQUIPO: Final[str] = "LIGA-00"
NOMBRE_EQUIPO: Final[str] = "Dragones del Almanzora"
GOLES_FAVOR: Final[list[int]] = [3, 1, 2, 0, 4, 2, 1, 3, 2, 0, 5, 1]
GOLES_CONTRA: Final[list[int]] = [1, 1, 3, 2, 0, 2, 0, 1, 1, 1, 2, 1]
OBJETIVO_PUNTOS: Final[int] = 30

# CONSTANTES DEL PROGRAMA
VERSION: Final[str] = "1.0.0"
AUTOR_A = Final[str] = "Juan Francisco García Díaz"
AUTOR_B = Final[str] = "Diego Esteban Sánchez Navarro"
AUTORES: Final[str] = f"{AUTOR_A} . {AUTOR_B}"
ANCHO_MENU: Final[int] = 52


def registrar(historial: list[str], entrada: str) -> None:
    """Añade la entrada al final del historial.
    Modifica la lista que recibe y no devuelve nada.
    Tampoco lanza excepciones
    """
    historial.append(entrada)
    