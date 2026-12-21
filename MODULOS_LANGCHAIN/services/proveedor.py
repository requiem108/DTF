"""Interfaz de texto para los nodos de LangGraph."""
import os

import httpx
from langchain_core.runnables import RunnableLambda


def requerido(nombre: str) -> str:
    valor = os.getenv(nombre, "").strip()
    if not valor:
        raise ValueError(f"Falta configurar {nombre} en el servicio agentes")
    return valor


def consultar(url: str, token: str, cuerpo: dict) -> dict:
    try:
        respuesta = httpx.post(
            url,
            headers={"Authorization": f"Bearer {token}"},
            json=cuerpo,
            timeout=httpx.Timeout(90, connect=8),
            follow_redirects=False,
        )
        respuesta.raise_for_status()
        datos = respuesta.json()
    except httpx.HTTPStatusError as error:
        raise RuntimeError(f"El proveedor devolvió HTTP {error.response.status_code}") from None
    except (httpx.HTTPError, ValueError):
        raise RuntimeError("Error de conexión o respuesta inválida del proveedor") from None
    if not isinstance(datos, dict):
        raise RuntimeError("Respuesta inesperada del proveedor")
    return datos


def qwen(texto: str) -> str:
    nivel = os.getenv("QWEN_TIER", "hard").lower()
    if nivel not in {"hard", "lite"}:
        raise ValueError("QWEN_TIER debe ser hard o lite")
    cuerpo = {"messages": [{"role": "user", "content": texto}]}
    if modelo := os.getenv("QWEN_MODEL", "").strip():
        cuerpo["model"] = modelo
    datos = consultar(requerido(f"QWEN_URL_{nivel.upper()}"), requerido("QWEN_TOKEN"), cuerpo)
    if "choices" in datos:
        return datos["choices"][0]["message"]["content"]
    return datos["candidates"][0]["content"]["parts"][0]["text"]


def openai(texto: str) -> str:
    datos = consultar(
        "https://api.openai.com/v1/responses",
        requerido("OPENAI_API_KEY"),
        {"model": requerido("OPENAI_MODEL"), "input": texto, "store": False},
    )
    if datos.get("status") != "completed":
        raise RuntimeError("OpenAI no completó la respuesta")
    return "".join(
        parte["text"]
        for elemento in datos["output"] if elemento["type"] == "message"
        for parte in elemento["content"] if parte["type"] == "output_text"
    )


def generar(texto: str) -> str:
    proveedor = os.getenv("DTF_LLM_PROVIDER", "qwen").lower()
    funcion = {"qwen": qwen, "openai": openai}.get(proveedor)
    if funcion is None:
        raise ValueError("DTF_LLM_PROVIDER debe ser qwen u openai")
    try:
        resultado = funcion(texto)
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("Formato de respuesta inesperado del proveedor") from None
    if not isinstance(resultado, str) or not resultado.strip():
        raise RuntimeError("El proveedor devolvió una respuesta vacía")
    return resultado.strip()


modelo = RunnableLambda(generar)


if __name__ == "__main__":
    print(modelo.invoke("Responde únicamente con el saludo Hola DTF."))
