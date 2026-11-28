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
    
    
def puntos_partida(resultado:str)-> int:
    if resultado != "V" or resultado != "D" or resultado!="E":
        return ValueError("No es un resultado")
    if resultado == "V":
        return 3
    elif resultado == "D":
        return 0
    else:
        return 1
    

if __name__ == "__name__":
    assert resultado_partida(3,1) == "V"
    assert resultado_partida(-1, 0) == ValueError
    assert puntos_partida("E") == 1
    assert puntos_partida("X") == ValueError
