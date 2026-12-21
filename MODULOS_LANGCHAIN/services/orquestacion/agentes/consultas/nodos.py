from .estado import EstadoConsulta


def responder(estado: EstadoConsulta) -> EstadoConsulta:
    return {"mensaje": f"LangGraph recibió «{estado['mensaje']}»"}
