from backend.db import get_db
from backend.models.destaques import get_destaque_schema

db = get_db()
destaques_collection = db["destaques"]

def listar_destaques():
    return list(destaques_collection.find({}, {"_id": 0}))

def adicionar_destaque(data):
    schema = get_destaque_schema()
    for field in schema.keys():
        if field not in data:
            return {"error": f"Campo '{field}' é obrigatório"}, 400
    destaques_collection.insert_one(data)
    return {"message": "Destaque adicionado com sucesso!"}, 201
