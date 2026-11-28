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
AUTOR_A: Final[str] = "Juan Francisco García Díaz"
AUTOR_B: Final[str] = "Diego Esteban Sánchez Navarro"
AUTORES: Final[str] = f"{AUTOR_A} . {AUTOR_B}"
ANCHO_MENU: Final[int] = 52
OPCION_MIN: Final[str] = 1
OPCION_SALIR: Final[str] = 6
TEMPORADAS_MIN: Final[int] = 1
TEMPORADAS_MAX: Final[int] = 500
SIMULAR_MIN: Final[int] = 1
SIMULAR_MAX: Final[int] = 20



def registrar(historial: list[str], entrada: str) -> None:
    """Añade la entrada al final del historial.
    Modifica la lista que recibe y no devuelve nada.
    Tampoco lanza excepciones
    """
    historial.append(entrada)


def mostrar_menu() -> None:
    """Muestra el título con el equipo y las opciones del menú."""
    print("")
    print("=" * ANCHO_MENU)
    print(f" {CODIGO_EQUIPO} · {NOMBRE_EQUIPO} ".center(ANCHO_MENU))
    print("=" * ANCHO_MENU)
    print("1. Resumen de la temporada")
    print("2. Jornada a jornada")
    print("3. Comparar el cálculo iterativo y el recursivo")
    print("4. Simular las próximas jornadas")
    print("5. Historial de la sesión")
    print("6. Salir")


def opcion_resumen(resultados: list[str], historial: list[str]) -> None:
    """Opción 1 que muestra jornadas, victorias, empates, derrotas, 
    puntos y se guarda en el historial"""
    jornadas = len(resultados)
    victorias = contar(resultados, VICTORIA)
    empates = contar(resultados, EMPATE)
    derrotas = contar(resultados, DERROTA)
    puntos = puntos_iterativa(resultados)
    print(f"Jornadas jugadas --> {jornadas}")
    print(f"Victorias: {victorias} --> {porcentaje(victorias, jornadas)}%")
    print(f"Empates: {empates} --> {porcentaje(empates, jornadas)}%")
    print(f"Derrotas: {derrotas} --> {porcentaje(derrotas, jornadas)}%")
    print(f"Puntos de liga: {puntos}")
    registrar(historial, f"Resumen: {puntos} puntos")


def opcion_jornadas(resultados: list[str], historial: list[str]) -> None:
    """Opción 2 mostramos una línea por jornada con marcador, 
    resultado y puntos. También se muestra la racha más larga
    al final y luego guardamos en el historial"""
    #Formato para que quede recto cuando lo mostremos
    print(f"{'Jornada':>7} {'Marcador':>8} {'Resultado':>9} {'Puntos':>6}")
    acumulados = 0
    for jornada, resultado in enumerate(resultados, start =1):
        favor = GOLES_FAVOR[jornada - 1]
        contra = GOLES_CONTRA[jornada - 1]
        acumulados = acumulados + puntos_partida(resultado)
        marcador = f"{favor}-{contra}"
        print(f"{jornada:>7} {marcador:>8} {resultado:>9} {acumulados:>6}")
    racha = racha_victorias(resultados)
    print("")
    print(f"*La racha más larga de victorias es de {racha} seguidas*")
    registrar(historial, f"Jornada a jornada: racha de {racha}")


def opcion_comparar(resultados: list[str], historial: list[str]) -> None:
    """Opción 3: compara el cálculo iterativo y el recursivo."""
    temporadas = pedir_entero(
        f"Temporadas ({TEMPORADAS_MIN}-{TEMPORADAS_MAX}): ",
        TEMPORADAS_MIN,
        TEMPORADAS_MAX,
    )
    todos: list[str] = []
    for _ in range(temporadas):
        for resultado in resultados:
            todos.append(resultado)
    print(f"Partidas en total: {len(todos)}")
    print(f"Iterativa: {puntos_iterativa(todos)} puntos")
    try:
        recursiva = puntos_recursiva(todos)
        print(f"Recursiva: {recursiva} puntos")
    except RecursionError:
        print("Recursiva: no llega, demasiadas llamadas (RecursionError)")
    registrar(historial, f"Comparación con {temporadas} temporadas")


def opcion_simular(resultados: list[str], historial: list[str]) -> None:
    """Opción 4: simula ganar las próximas jornadas sin cambiar la real."""
    puntos = puntos_iterativa(resultados)
    print(f"Puntos actuales: {puntos} · objetivo: {OBJETIVO_PUNTOS}")
    print(
        "Victorias necesarias para el objetivo: "
        f"{victorias_necesarias(puntos, OBJETIVO_PUNTOS)}"
    )
    jornadas = pedir_entero(
        f"Jornadas que se simulan ({SIMULAR_MIN}-{SIMULAR_MAX}): ",
        SIMULAR_MIN,
        SIMULAR_MAX,
    )
    simulada = con_victorias(resultados, jornadas)
    puntos_simulados = puntos_iterativa(simulada)
    print(
        f"Ganando las {jornadas} próximas: {puntos_simulados} puntos "
        f"en {len(simulada)} jornadas"
    )
    if puntos_simulados >= OBJETIVO_PUNTOS:
        print("Así se alcanza el objetivo")
    else:
        print("Así no se alcanza el objetivo")
    print(f"La temporada real sigue con {len(resultados)} jornadas")
    registrar(
        historial, f"Simulación de {jornadas} victorias: {puntos_simulados}"
    )


def opcion_historial(resultados: list[str], historial: list[str]) -> None:
    """Opcion 5 que muestra el historial con todo lo que hemos ido
    guardando en el resto de opciones"""
    if not historial:
        print("Todavía no has usado ninguna opción.")
        return
    for numero, entrada in enumerate(historial, start=1):
        print(f"{numero}. {entrada}")


def main() -> None:
    """FUnción main para mostrar el menú y con sun switch para
    poder seleccionar la opción que queramos o salir
    Aquí es donde se crea el historial que vamos a rellenar"""
    resultados = resultados_temporada(GOLES_FAVOR, GOLES_CONTRA)
    historial: list[str] = []
    print(f"Gestor de temporada {VERSION} · {AUTORES}")
    try:
        while True:
            mostrar_menu()
            opcion = pedir_entero("Opción: ", OPCION_MIN, OPCION_SALIR)
            print("")
            match opcion:
                case 1:
                    opcion_resumen(resultados, historial)
                case 2:
                    opcion_jornadas(resultados, historial)
                case 3:
                    opcion_comparar(resultados, historial)
                case 4:
                    opcion_simular(resultados, historial)
                case 5:
                    opcion_historial(resultados, historial)
                case 6:
                    print("Hasta pronto.")
                    break
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma interrumpido. Hasta pronto.")


if __name__ == "__main__":
    main()