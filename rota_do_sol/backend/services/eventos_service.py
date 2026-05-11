from backend.db import get_db
from backend.models.eventos import get_evento_schema

db = get_db()
eventos_collection = db["eventos"]

def listar_eventos():
    return list(eventos_collection.find({}, {"_id": 0}))

def adicionar_evento(data):
    schema = get_evento_schema()
    for field in schema.keys():
        if field not in data:
            return {"error": f"Campo '{field}' é obrigatório"}, 400
    eventos_collection.insert_one(data)
    return {"message": "Evento adicionado com sucesso!"}, 201