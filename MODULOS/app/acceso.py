import os
from hashlib import sha256
from secrets import token_urlsafe

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from psycopg.rows import dict_row
from pwdlib import PasswordHash
from pydantic import BaseModel, Field

from .db import conexion

router = APIRouter(prefix="/api/acceso")
COOKIE = "dtf_sesion"
CLAVES = PasswordHash.recommended()
HASH_AUSENTE = CLAVES.hash(token_urlsafe(32))
VIGENCIA = int(os.getenv("DTF_SESSION_SECONDS", "28800"))
if VIGENCIA < 1:
    raise ValueError("DTF_SESSION_SECONDS debe ser positivo")
SEGURA = os.getenv("DTF_COOKIE_SECURE", "false").lower() == "true"
ORIGENES = os.getenv("DTF_ORIGINS", "http://127.0.0.1:5173,http://localhost:5173").split(",")
if os.getenv("CODESPACE_NAME") and os.getenv("GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN"):
    ORIGENES.append(f"https://{os.environ['CODESPACE_NAME']}-5173.{os.environ['GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN']}")
    SEGURA = True


class Credenciales(BaseModel):
    correo: str = Field(min_length=1, max_length=254)
    clave: str = Field(min_length=1, max_length=256)


def csrf(request: Request):
    if request.headers.get("origin") not in ORIGENES or request.headers.get("x-dtf-csrf") != "1":
        raise HTTPException(403, "Origen de solicitud no permitido")


def huella(token):
    return sha256(token.encode()).digest()


def sesion_activa(request: Request):
    token = request.cookies.get(COOKIE)
    if not token or len(token) != 43:
        raise HTTPException(401, "Inicia sesión")
    with conexion() as conn, conn.cursor(row_factory=dict_row) as cursor:
        sesion = cursor.execute(
            """SELECT s.id AS sesion_id, s.vence_en, u.id AS usuario_id, u.nombre,
                      u.tienda_id, t.nombre AS tienda
               FROM public.sesiones s
               JOIN public.usuarios u ON u.id = s.usuario_id
               JOIN public.tiendas t ON t.id = u.tienda_id
               WHERE s.token_hash = %s AND s.revocada_en IS NULL
                 AND s.vence_en > now() AND u.activo""",
            (huella(token),),
        ).fetchone()
    if sesion is None:
        raise HTTPException(401, "Inicia sesión")
    return sesion


@router.post("/login", dependencies=[Depends(csrf)], status_code=204)
def login(datos: Credenciales, request: Request, response: Response):
    with conexion() as conn, conn.cursor(row_factory=dict_row) as cursor:
        usuario = cursor.execute(
            "SELECT id, clave_hash, activo FROM public.usuarios WHERE correo = %s",
            (datos.correo.strip().lower(),),
        ).fetchone()
        valida = CLAVES.verify(datos.clave, usuario["clave_hash"] if usuario else HASH_AUSENTE)
        if not valida or not usuario or not usuario["activo"]:
            raise HTTPException(401, "Correo o contraseña incorrectos")
        previo = request.cookies.get(COOKIE)
        if previo:
            cursor.execute(
                "UPDATE public.sesiones SET revocada_en = now() WHERE token_hash = %s AND revocada_en IS NULL",
                (huella(previo),),
            )
        token = token_urlsafe(32)
        cursor.execute(
            """INSERT INTO public.sesiones (usuario_id, token_hash, vence_en)
               VALUES (%s, %s, now() + make_interval(secs => %s))""",
            (usuario["id"], huella(token), VIGENCIA),
        )
    response.set_cookie(COOKIE, token, max_age=VIGENCIA, httponly=True, secure=SEGURA, samesite="lax")


@router.get("/sesion")
def consultar(sesion=Depends(sesion_activa)):
    return {campo: sesion[campo] for campo in ("usuario_id", "nombre", "tienda_id", "tienda", "vence_en")}


@router.post("/logout", dependencies=[Depends(csrf)], status_code=204)
def logout(request: Request, response: Response):
    token = request.cookies.get(COOKIE)
    if token:
        with conexion() as conn:
            conn.execute(
                "UPDATE public.sesiones SET revocada_en = now() WHERE token_hash = %s AND revocada_en IS NULL",
                (huella(token),),
            )
    response.delete_cookie(COOKIE, httponly=True, secure=SEGURA, samesite="lax")
