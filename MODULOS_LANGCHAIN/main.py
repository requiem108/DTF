from fastapi import FastAPI

from MODULOS.CONSULTAS.router import router as router_consultas
from MODULOS.salud import router as router_salud

app = FastAPI(title="DTF Agentes")
app.include_router(router_salud)
app.include_router(router_consultas)
