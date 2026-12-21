import json
import os
from urllib.request import urlopen


from fastapi import Depends, FastAPI, HTTPException
from psycopg.rows import dict_row

from .acceso import router, sesion_activa
from .db import conexion, conexion_tienda

app = FastAPI(title="DTF Demo", docs_url=None, redoc_url=None, openapi_url=None)


app.include_router(router)

@app.middleware("http")
async def sin_cache(request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/api/salud")
def salud():
    with conexion() as conn:
        conn.execute("SELECT 1").fetchone()
    return {"estado": "ok"}


@app.get("/api/agentes/prueba")
def probar_agente(_sesion=Depends(sesion_activa)):
    url = os.environ["AGENTES_URL"] + "/prueba"
    try:
        # Permitir que el desarrollador se detenga en el nodo del grafo.
        with urlopen(url, timeout=300) as respuesta:
            return json.load(respuesta)
    except OSError as error:
        raise HTTPException(503, "Agente no disponible") from error


@app.get("/api/proyectos")
def proyectos(_sesion=Depends(sesion_activa)):
    with conexion() as conn, conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute("SELECT id, nombre, descripcion, estado FROM proyectos ORDER BY id")
        return cursor.fetchall()


@app.get("/api/tienda/resumen")
def resumen(sesion=Depends(sesion_activa)):
    with conexion_tienda(sesion["tienda_id"]) as conn, conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute("SET LOCAL statement_timeout = '3s'")
        ventas = cursor.execute(
            """SELECT producto, sum(cantidad) AS unidades, sum(importe) AS importe
               FROM public.ventas_pagadas
               WHERE fecha >= %s::timestamp AT TIME ZONE %s
                 AND fecha < %s::timestamp AT TIME ZONE %s
               GROUP BY producto_id, producto ORDER BY importe DESC, producto_id""",
            ("2026-11-01", "America/Mexico_City", "2026-12-01", "America/Mexico_City"),
        ).fetchall()
        reposicion = cursor.execute(
            """SELECT producto, existencia, minimo, faltante FROM public.existencias
               WHERE faltante > 0 ORDER BY faltante DESC, producto_id"""
        ).fetchall()
    return {
        "usuario_id": sesion["usuario_id"],
        "ventas": ventas,
        "reposicion": reposicion,
        "totales": {
            "importe": sum(fila["importe"] for fila in ventas),
            "unidades": sum(fila["unidades"] for fila in ventas),
            "productos_por_reponer": len(reposicion),
        },
    }
