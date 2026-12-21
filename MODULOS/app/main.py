import json
import os
from urllib.request import urlopen

import psycopg
from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row

app = FastAPI(title="DTF Demo", docs_url=None, redoc_url=None, openapi_url=None)


def conexion():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "dtf"),
        user=os.getenv("DB_USER", "dtf"),
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    )


@app.get("/api/salud")
def salud():
    with conexion() as conn:
        conn.execute("SELECT 1").fetchone()
    return {"estado": "ok"}


@app.get("/api/agentes/prueba")
def probar_agente():
    url = os.environ["AGENTES_URL"] + "/prueba"
    try:
        # Permitir que el desarrollador se detenga en el nodo del grafo.
        with urlopen(url, timeout=300) as respuesta:
            return json.load(respuesta)
    except OSError as error:
        raise HTTPException(503, "Agente no disponible") from error


@app.get("/api/proyectos")
def proyectos():
    with conexion() as conn, conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute("SELECT id, nombre, descripcion, estado FROM proyectos ORDER BY id")
        return cursor.fetchall()
