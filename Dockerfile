FROM python:3.14-slim

LABEL org.opencontainers.image.title="liga-07" \
    org.opencontainers.image.description="Análisis de la temporada de un equipo de la liga de videojuegos" \
    org.opencontainers.image.version="1.0.0" \
    org.opencontainers.image.authors="Juan Francisco Garcia Diaz, Diego Esteban Sanchez Navarro" \
    org.opencontainers.image.source="https://github.com/desn2001/liga-07"

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

RUN python -m pytest -q

CMD ["python", "main.py"]