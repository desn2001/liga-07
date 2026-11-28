""" FUNCIONES PARA ANALIZAR LA PUNTUACIÓN"""

def resultado_partida(favor:int, contra:int)-> str:
    """Devuelve V, D o R según los resultados o 
    ValueError si favor o contra son negativos"""
    if favor <0 or contra<0:
        raise ValueError("Los resultados no pueden ser negativos")
    if favor > contra:
        return "V"
    elif contra > favor:
        return "D"
    else:
        return "E"
    
    
def puntos_partida(resultado:str)-> int:
    if resultado not in {"V", "D", "E"}:
        raise ValueError("No es un resultado")
    if resultado == "V":
        return 3
    elif resultado == "D":
        return 0
    else:
        return 1

def porcentaje(parte: int, total: int) -> float:
    """Devuelve que porcentaje es parte de total
    redondeado a un decimal y que lance error
    total no es mayor que 0"""
    if total<=0:
        raise ValueError("Total debe ser mayor que 0")
    
    resultado = round(parte / total * 100, 1)
    return resultado
    

if __name__ == "__main__":
    assert resultado_partida(3,1) == "V"
    
    try:
        resultado_partida(-1, 0)
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
    
    assert puntos_partida("E") == 1
    
    try:
        puntos_partida("X")
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
    
    assert porcentaje(1,3) == 33.3
    
    try:
        porcentaje(5,0)
        assert False, "Debería haber lanzado ValueError"
    except ValueError:
        pass
