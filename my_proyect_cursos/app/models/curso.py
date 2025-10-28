from app.config.mysqlconnection import connectToMySQL
import flask import Flask

#Nombre de la base de datos
DB_NAME = "esquema_estudiantes_cursos"

class Curso:
    def __init__(self, data): # aqui van los datos de la base de datos
        self.id = data['id']
        self.nombre = data['nombre']
        self.descripcion = data['descripcion']
        self.create_at = data['create_at']
        self.update_at = data['update_at']
        self.estudiantes = [] # Lista para almacenar estudiantes relacionados con el curso

    @classmethod # forma de obtener todos los cursos creados por el usuario
    def get_all(cls): # el "cls" es una referencia a la clase misma
        query = "SELECT * FROM cursos ORDER BY nombre ASC;"
        results = connectToMySQL(DB_NAME).query_db(query)
        cursos = []
        if results:
            for curso_data in results:
                cursos(cls(curso_data)) # Crea una instancia de Curso para cada resultado
        return cursos

    @classmethod
    def get_one_whith_estudiantes(cls, curso_id):
        query = """SELECT c.*, e.id AS estudiante_id,
                e.nombre AS estudiante_nombre,
                e.apellido AS estudiante_apellido, 
                e.email AS estudiante_email, 
                FROM cursos c
                LEFT JOIN estudiantes e ON c.id = e.curso_id
                WHERE c.id = %(id)s;""" 
        data = {'id': curso_id}
        results = connectToMySQL(DB_NAME).query_db(query, data)
        if not results:
            return None
        # Crea una instancia de Curso una sola vez
        curso = cls(results[0])# usa el primer resultado para los datos del curso
        # agrega estudiantes si existen
        for row in results:
            if row['estudiante_id']: #si hay datos de estudiante, entonces crea una instancia de Estudiante
                estudiante = {
                    'id': row['estudiante_id'],
                    'nombre': row['estudiante_nombre'],
                    'apellido': row['estudiante_apellido'],
                    'email': row['estudiante_email'],
                    'curso_id': row['id'], #este es el id del curso al que pertenece el estudiante (es la clave foránea)
                    'create_at': row['create_at'],
                    'update_at': row['update_at']
                }
                #importar estudiantes aqui para evitar importacion circular
                from app.models.estudiante import Estudiante
                curso.estudiantes.append(Estudiante(estudiante_data)) # Agrega el estudiante a la lista
        return curso
    
    @classmethod
    def update(cls, data):
        query = """
            UPDATE cursos 
            SET nombre = %(nombre)s,
            descripcion = %(descripcion)s,
            update_at = NOW() 
            WHERE id = %(id)s;
            """
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @classmethod
    def delete(cls, curso_id):
        query = "DELETE FROM cursos WHERE id = %(id)s;"
        data = {'id': curso_id}
        return connectToMySQL(DB_NAME).query_db(query, data)
    
    @staticmethod
    def validate_curso(curso):
        is_valid = True
        if len(curso['nombre']) < 3:
            flash("El nombre del curso debe tener al menos 3 caracteres.", "curso")
            is_valid = False
        return is_valid

