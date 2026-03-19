from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI(title="API de predicción de alquiler")

modelo = joblib.load("modelo_alquiler.pkl")
columnas_modelo = joblib.load("columnas_modelo.pkl")

class InmuebleInput(BaseModel):
    Provincia: str
    Lugar_modelo: str
    Num_dormitorios: float
    Num_banos: float
    Area: float
    Num_garages: float

@app.get("/")
def home():
    return {"mensaje": "API activa"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: InmuebleInput):
    nuevo = pd.DataFrame([{
        "Provincia": data.Provincia,
        "Lugar_modelo": data.Lugar_modelo,
        "Num. dormitorios": data.Num_dormitorios,
        "Num. banos": data.Num_banos,
        "Area": data.Area,
        "Num. garages": data.Num_garages
    }])

    nuevo = pd.get_dummies(nuevo, columns=["Provincia", "Lugar_modelo"])
    nuevo = nuevo.reindex(columns=columnas_modelo, fill_value=0)

    pred = modelo.predict(nuevo)

    return {
        "precio_estimado": float(pred[0])
    }