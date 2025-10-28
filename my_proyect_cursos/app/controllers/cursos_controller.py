
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.curso import Curso
cursos_bp = Blueprint('cursos', __name__) # Define el Blueprint para los cursos

# Ruta para mostrar todos los cursos y el formulario para crear un nuevo curso
@cursos_bp.route('/')
@cursos_bp.route('/cursos')
def index():
    cursos = Curso.get_all()  # Obtiene todos los cursos
    return render_template('cursos.html', cursos=cursos)

# Ruta para procesar la creación de un nuevo curso
@cursos_bp.route('/cursos/new', methods=['POST'])
def create():
    if not Curso.validate_curso(request.form):
        return redirect(url_for('cursos.index'))

# ruta para mostrar un curso específico y sus estudiantes
@cursos_bp.route('/cursos/<int:curso_id>')
def show_curso(curso_id):
    curso = Curso.get_one_whith_estudiantes(curso_id)
    if not curso:
        flash("Curso no encontrado.", "curso_error")
        return redirect(url_for('cursos.index'))
    return render_template('mostrar_curso.html.html', curso=curso)

# Ruta para mostrar el formulario de edición de un curso
@cursos_bp.route('/cursos/<int:curso_id>/edit')
def edit_curso(curso_id):
    curso = Curso.get_one_whith_estudiantes(curso_id)
    if not curso:
        flash("Curso no encontrado.", "curso_error")
        return redirect(url_for('cursos.index'))
    return render_template('editar_curso.html', curso=curso)

# ruta para procesar la actualizacion de un curso
@cursos_bp.route('/cursos/<int:curso_id>/update', methods=['POST'])
def update_curso(curso_id):
    if not Curso.validate_curso(request.form):
        return redirect(url_for('cursos.edit_curso', curso_id=curso_id))
    
    data = {
        'id': curso_id,
        'nombre': request.form['nombre'],
        'descripcion': request.form['descripcion']
    }
    Curso.update(data)
    flash("Curso actualizado con exito.", "curso_success")
    return redirect(url_for('cursos.show_curso', curso_id=curso_id))

# Ruta para eliminar un curso
@cursos_bp.route('/cursos/<int:curso_id>/delete', methods=['POST'])
def delete_curso(curso_id):
    if not Curso.delete(curso_id):
        flash("Curso eliminado con exito.", "curso_success")
    else:
        flash("Error al eliminar el curso.", "curso_error")
    return redirect(url_for('cursos.index'))