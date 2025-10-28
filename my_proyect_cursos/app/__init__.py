from app.config.mysqlconnection import connectToMySQL

app = flask(__name__)
app.secret_key = "contraseña" # esta es la clave secreta que se usa para encriptar las sesiones

#importa y registra tus Blueprints (controllers)
from app.controllers import cursos_controller
from app.controllers import estudiantes_controller

# Registra los Blueprints
app.register_blueprint(cursos_controller.cursos_bp)
app.register_blueprint(estudiantes_controller.estudiantes_bp)