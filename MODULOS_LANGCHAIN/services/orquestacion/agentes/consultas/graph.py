from langgraph.graph import END, START, StateGraph

from .estado import EstadoConsulta
from .nodos import responder


def construir_grafo():
    grafo = StateGraph(EstadoConsulta)
    grafo.add_node("responder", responder)
    grafo.add_edge(START, "responder")
    grafo.add_edge("responder", END)
    return grafo.compile()
