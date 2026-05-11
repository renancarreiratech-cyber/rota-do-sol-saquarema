from backend.db import get_db
from backend.models.hospedagens import get_hospedagem_schema

db = get_db()
hospedagens_collection = db["hospedagens"]

def listar_hospedagens():
    return list(hospedagens_collection.find({}, {"_id": 0}))

def adicionar_hospedagem(data):
    schema = get_hospedagem_schema()
    for field in schema.keys():
        if field not in data:
            return {"error": f"Campo '{field}' é obrigatório"}, 400
    hospedagens_collection.insert_one(data)
    return {"message": "Hospedagem adicionada com sucesso!"}, 201