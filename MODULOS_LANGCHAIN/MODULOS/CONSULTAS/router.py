from fastapi import APIRouter

from services.orquestacion.agentes.consultas.graph import construir_grafo

from .schemas import RespuestaPrueba

router = APIRouter()
prueba = construir_grafo()


@router.get("/prueba", response_model=RespuestaPrueba)
def ejecutar():
    return prueba.invoke({"mensaje": "Hola desde DTF"})
