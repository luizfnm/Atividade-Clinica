from flask import Flask
from config.database import Base, engine
from models.tutor import Tutor
from routes.tutor_routes import tutor_bp
from models.ADM import ADM
from models.Animal import Animal
from routes.auth_routes import auth_bp
from routes.Animal_routes import animal_bp
from routes.Agendamento_routes import agendamento_bp

app = Flask(__name__)

Base.metadata.create_all(engine)

app.register_blueprint(tutor_bp)
app.register_blueprint(animal_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(agendamento_bp, url_prefix='/agendamentos')

if __name__ == "__main__":
   app.run(debug=True)