# Gestor de temporada · LIGA-07


Programa de consola, en Python, que analiza la temporada de un equipo de la
liga de videojuegos del club de e-sports del instituto: partidas ganadas,
empatadas y perdidas, puntos jornada a jornada, mejor racha y victorias que
faltan para el objetivo. Actividad evaluable de la UD3 de IC44
(Fundamentos de programación en Python).


## Equipo


**LIGA-07 · Búhos del Castillo** · objetivo: 32 puntos.


## Autores


- Juan Francisco García Díaz (`jufraa`)
- Diego Esteban Sánchez Navarro (`desn2001`)


## Cómo se ejecuta


### Desde Docker Hub


```
docker run --rm -it --pull always desn2001/liga-07:1.0.0
```


### En local


Necesita Python 3.10 o superior (usa `match`). Desde la carpeta del proyecto:


```
python -m venv .venv
source .venv/bin/activate        
Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```


## Cómo se pasan las pruebas


Desde la carpeta del proyecto y con el entorno virtual activado:


```
python -m pytest -v
```


Las pruebas también se ejecutan al construir la imagen de Docker
(`RUN python -m pytest -q`). Si alguna prueba falla la imagen no se construye.


Cada módulo del paquete lleva sus valores de control en un bloque
`if __name__ == "__main__":`. Se ejecutan desde la carpeta del proyecto con
`python -m calculos.puntuacion` y `python -m calculos.temporada`.


## Estructura del proyecto


```
liga-07/
├── main.py              
├── entrada.py           
├── calculos/
│   ├── __init__.py      
│   ├── puntuacion.py    
│   └── temporada.py     
├── test_puntuacion.py   
├── test_temporada.py    
├── requirements.txt     
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```


## Menú


1. Resumen de la temporada
2. Jornada a jornada
3. Comparar el cálculo iterativo y el recursivo
4. Simular las próximas jornadas
5. Historial de la sesión
6. Salir
