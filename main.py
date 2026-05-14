from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime

import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

#os.environ para despliegue. Descomente cuando ya probó todo local.
client = MongoClient(os.environ["MONGO_URI"])
# TODO: conectarse al cluster Admonsis  
# client = MongoClient("mongodb://<usuario>:<contraseña>@157.253.236.88:8087")

# TODO: conectarse a la base de datos Admonsis  
# db = client["ISIS*******"]
db = client["ISIS2304A29202610"]


@app.get("/")
def inicio():
    return {"estado": "API funcionando correctamente"}

@app.get('/bares/{bar_id}/comentarios')
def get_comentarios(bar_id: int):
    coleccion = db['comentarios_bares']
    comentarios = list(coleccion.find({"bar_id": bar_id}))
    return [serialize(c) for c in comentarios]

@app.post('/bares/{bar_id}/comentarios')
def post_comentario(bar_id: int, datos: dict):
    coleccion = db["comentarios_bares"]
    datos['bar_id'] = bar_id
    datos['fecha']  = datetime.now().isoformat()
    resultado = coleccion.insert_one(datos)    
    return {"inserted_id": str(resultado.inserted_id)}

@app.get("/bares/{bar_id}/eventos")
def get_eventos(bar_id: int):
    coleccion = db["eventos"]
    eventos = list(coleccion.find({"bar_id": bar_id}))
    return [serialize(e) for e in eventos]

@app.post('/bares/{bar_id}/eventos')
def post_evento(bar_id: int, datos: dict):
    datos['bar_id'] = bar_id
    datos['fecha_creacion'] = datetime.now().isoformat()
    coleccion = db["eventos"]
    resultado = coleccion.insert_one(datos)
    return {'mensaje': 'Evento guardado', 'id': str(resultado.inserted_id)}


# TODO: implementar GET /bares/{bar_id}/eventos
# Debe retornar todos los eventos del bar desde la colección 'eventos'

# TODO: implementar POST /bares/{bar_id}/eventos  
# Debe insertar el evento en la colección 'eventos'
# Recuerde agregar bar_id y fecha_creacion al documento antes de insertar

def serialize(doc):
    doc["_id"] = str(doc["_id"])
    return doc