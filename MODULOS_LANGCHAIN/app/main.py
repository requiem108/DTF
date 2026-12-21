"""Prueba local de la ruta de depuración, sin modelo externo."""
from typing import TypedDict

from fastapi import FastAPI
from langgraph.graph import END, START, StateGraph

app = FastAPI(title="DTF Agentes")


class Estado(TypedDict):
    mensaje: str


def responder(estado: Estado) -> Estado:
    return {"mensaje": f"LangGraph recibió «{estado['mensaje']}»"}


grafo = StateGraph(Estado)
grafo.add_node("responder", responder)
grafo.add_edge(START, "responder")
grafo.add_edge("responder", END)
prueba = grafo.compile()


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.get("/prueba")
def ejecutar():
    return prueba.invoke({"mensaje": "Hola desde DTF"})
