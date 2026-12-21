import sys
from getpass import getpass

from .acceso import CLAVES
from .db import conexion


def provisionar():
    if not sys.stdin.isatty():
        raise SystemExit("Ejecuta este comando en una terminal interactiva.")
    cuentas = [(1, "ana@centro.example", "Ana"), (2, "leo@norte.example", "Leo")]
    filas = []
    for tienda, correo, nombre in cuentas:
        clave = getpass(f"Contraseña de {correo}: ")
        if not 12 <= len(clave) <= 256 or clave != getpass("Confirmar: "):
            raise SystemExit("Usa 12 a 256 caracteres y confirma la misma contraseña.")
        filas.append((tienda, correo, nombre, CLAVES.hash(clave)))
    with conexion() as conn, conn.cursor() as cursor:
        cursor.executemany(
            """INSERT INTO public.usuarios (tienda_id, correo, nombre, clave_hash)
               VALUES (%s, %s, %s, %s) ON CONFLICT (correo) DO NOTHING""",
            filas,
        )
        print(f"Cuentas creadas: {cursor.rowcount}. Las cuentas existentes se conservan.")


if __name__ == "__main__":
    provisionar()
