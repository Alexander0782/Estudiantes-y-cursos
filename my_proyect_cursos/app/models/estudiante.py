from app.config.mysqlconnection import connectToMySQL
from flask import Flash
import re # para validar el email, importamos la libreria re

#Nombre de la base de datos
DB_NAME = "esquema_estudiantes_cursos"
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')  
# expresion regular para validar, lo q quiere decir que el email debe tener un formato valido
# la "r" antes de la cadena indica que es una cadena cruda, lo que significa que los caracteres de escape se interpretan literalmente
# el "^" indica el inicio de la cadena, y el "$" indica el final de la cadena
# el "@" indica que debe haber un símbolo de arroba en el email
# el "\." indica que debe haber un punto en el email

class Estudiante:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.curso_id = data['curso_id'] if 'curso_id' in data else None # esta la llave foránea, puede ser None si no pertenece a un curso (opcional lo ultimo)
        self.create_at = data['create_at']
        self.update_at = data['update_at']

    @classmethod
    def save(cls, data):
        query = "INSERT INTO estudiantes (nombre, apellido, email, curso_id) VALUES (%(nombre)s, %(apellido)s, %(email)s, %(curso_id)s);"
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @classmethod
    def get_one(cls, estudiante_id):
        query = "SELECT * FROM estudiantes WHERE id = %(id)s;"
        data = {'id': estudiante_id}
        result = connectToMySQL(DB_NAME).query_db(query, data)
        if result:
            return cls(result[0])
        return None # Si no se encuentra el estudiante, retorna None
    
    @classmethod
    def update(cls, data):
        query = "UPDATE estudiantes SET nombre = %(nombre)s, apellido = %(apellido)s, email = %(email)s, curso_id = %(curso_id)s NOW() WHERE id = %(id)s;"
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @classmethod
    def delete(cls, estudiante_id):
        query = "DELETE FROM estudiantes WHERE id = %(id)s;"
        data = {'id': estudiante_id}
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @staticmethod
    def validate_estudiante(estudiante):
        is_valid = True
        if len(estudiante['nombre']) < 2:
            flash("El nombre debe tener al menos 2 caracteres.", "estudiante_error")
            is_valid = False
        if len(estudiante['apellido']) < 2:
            flash("El apellido debe tener al menos 2 caracteres.", "estudiante_error")
            is_valid = False
        if not EMAIL_REGEX.match(estudiante['email']):
            flash("El email no es válido.", "estudiante_error")
            is_valid = False
            # Verifica si el email tiene un formato válido
        query = "SELECT * FROM estudiantes WHERE email = %(email)s;"
        data = {'email': estudiante['email']}
        result = connectToMySQL(DB_NAME).query_db(query, data)
        if result and result[0]['id'] != estudiante['id']:
            flash("El email ya está en uso.", "estudiante_error")
            is_valid = False
        if estudiante['curso_id'] is None:
            flash("El estudiante debe estar asignado a un curso.", "estudiante_error")
            is_valid = False
        return is_valid
    
    