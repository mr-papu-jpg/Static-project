from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app= FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return {"mensaje": "Bienvenido a la API de manejo de archivo estaticos.\nVe a '/static/test.html'"}
