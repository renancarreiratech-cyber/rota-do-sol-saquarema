from backend.db import get_db
from backend.models.categorias import get_categoria_schema

db = get_db()
categorias_collection = db["categorias"]

def listar_categorias():
    return list(categorias_collection.find({}, {"_id": 0}))

def adicionar_categoria(data):
    schema = get_categoria_schema()
    for field in schema.keys():
        if field not in data:
            return {"error": f"Campo '{field}' é obrigatório"}, 400
    categorias_collection.insert_one(data)
    return {"message": "Categoria adicionada com sucesso!"}, 201
