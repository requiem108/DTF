from pydantic import BaseModel


class RespuestaPrueba(BaseModel):
    mensaje: str
