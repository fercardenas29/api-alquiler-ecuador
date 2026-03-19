# Predicción de precios de alquiler de inmuebles en Ecuador

## Descripción de la solución

Este proyecto desarrolla una solución de Machine Learning para predecir el precio de alquiler de bienes inmuebles en Ecuador.

La solución fue construida a partir de un dataset de propiedades en alquiler y utiliza un modelo de regresión entrenado con las siguientes variables:

- Provincia
- Lugar
- Número de dormitorios
- Número de baños
- Área
- Número de garajes

Como parte del proceso, se realizó limpieza y preparación de datos, incluyendo:

- normalización de la variable de ubicación
- tratamiento de valores faltantes
- transformación de variables categóricas a variables numéricas
- entrenamiento de un modelo de regresión lineal

Finalmente, el modelo fue expuesto mediante una API REST desarrollada con FastAPI y desplegada públicamente para poder ser consumida desde herramientas como Postman o curl.

---

## Tecnologías utilizadas

- Python
- Pandas
- Scikit-learn
- FastAPI
- Uvicorn
- Joblib
- Render

---

## Repositorio Analisis

https://github.com/fercardenas29/resolution-adalab-persel

## Instrucciones de uso de la API

La API permite predecir el precio estimado de alquiler de un inmueble.

### Endpoint

https://api-alquiler-ecuador.onrender.com/docs

```http
POST /predict
```
