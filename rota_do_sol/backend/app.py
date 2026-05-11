from flask import Flask
from backend.config import Config
from backend.routes.categorias import categorias_bp
from backend.routes.eventos import eventos_bp
from backend.routes.hospedagens import hospedagens_bp
from backend.routes.destaques import destaques_bp

app = Flask(__name__)

# Registrar blueprints
app.register_blueprint(categorias_bp, url_prefix="/api/categorias")
app.register_blueprint(eventos_bp, url_prefix="/api/eventos")
app.register_blueprint(hospedagens_bp, url_prefix="/api/hospedagens")
app.register_blueprint(destaques_bp, url_prefix="/api/destaques")

if __name__ == "__main__":
    print("Iniciando servidor Flask...")
    app.run(port=Config.PORT, debug=Config.DEBUG)
