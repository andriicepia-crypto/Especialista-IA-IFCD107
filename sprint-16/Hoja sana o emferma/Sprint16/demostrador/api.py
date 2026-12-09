"""API local del modelo de hojas de patata. Lanzar con: uvicorn api:app --reload"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from logica import cargar_modelo, predecir_hoja

app = FastAPI(title="Salud de Hojas de Patata · Equipo 5 Green", version="1.0")
modelo, meta = cargar_modelo()


class HojaPatata(BaseModel):
    ancho: int = Field(ge=64, le=4096)
    alto: int = Field(ge=64, le=4096)
    brillo: float = Field(ge=0.0, le=255.0)
    contraste: float = Field(ge=0.0, le=128.0)
    verdor: float = Field(ge=-100.0, le=100.0)


@app.get("/salud")
def salud():
    return {"estado": "ok", "modelo": meta["nombre"], "auc_test": meta["auc_test"], "f1_macro_test": meta["f1_macro_test"]}


@app.post("/predecir")
def predecir(hoja: HojaPatata):
    resultado = predecir_hoja(hoja.model_dump(), modelo, meta)
    if resultado["errores"]:
        raise HTTPException(status_code=422, detail=resultado["errores"])
    return resultado
