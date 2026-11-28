"""ENTRADA DE DATOS POR TECLADO"""

def pedir_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un entero por teclado hasta que sea válido y esté
    en el rango que se le especifica
    Devuelve el entero introducido. Captura el ValueError de int()
    Y vuelve a pedir número sin lanzar excepciones y parar
    el programa aunque si que muestra mensaje de error"""
    
    while True:
        texto = input(mensaje)
        try:
            numero = int(texto)
        except ValueError:
            print(f"<{texto}> no es un número")
            continue
        if numero < minimo or numero > maximo:
            print(f"El número tiene que estar entre {minimo}"
                  + f" y {maximo}")
            continue
        return numero