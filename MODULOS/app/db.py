import os

import psycopg


def conectar(usuario, clave):
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "dtf"),
        user=usuario,
        password=clave,
        connect_timeout=3,
    )


def conexion():
    return conectar(os.getenv("DB_USER", "dtf"), os.environ["DB_PASSWORD"])


def conexion_tienda(tienda_id):
    roles = {
        1: ("dtf_centro", "DTF_CENTRO_PASSWORD"),
        2: ("dtf_norte", "DTF_NORTE_PASSWORD"),
    }
    usuario, variable = roles[tienda_id]
    conn = conectar(usuario, os.environ[variable])
    conn.read_only = True
    return conn
