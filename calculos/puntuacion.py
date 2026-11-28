""" FUNCIONES PARA ANALIZAR LA PUNTUACIÓN"""

def resultado_partida(favor:int, contra:int)-> str:
    """Devuelve V, D o R según los resultados o 
    ValueError si favor o contra son negativos"""
    if favor <0 or contra<0:
        return ValueError("Los resultados no pueden ser negativos")
    elif favor > contra:
        return "V"
    elif contra > favor:
        return "D"
    else:
        return "E"
    

if __name__ == "__name__":
    assert resultado_partida(3,1) == "V"
    assert resultado_partida(-1,0) == ValueError