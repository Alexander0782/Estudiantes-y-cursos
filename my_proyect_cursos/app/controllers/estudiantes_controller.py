from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.estudiante import Estudiante
from app.models.curso import Curso # necesitamos el modelo Curso para el dropdown de cursos. el dropdown es un select en el formulario

estudiantes_bp = Blueprint('estudiantes', __name__) # Define el Blueprint para los estudiantes

# Ruta para mostrar todos los estudiantes y el formulario para crear un nuevo estudiante
@estudiantes_bp.route('/estudiantes/new')
def new_estudiante():
    cursos = Curso.get_all() # Obtiene todos los cursos para el dropdown
    return render_template('nuevo_estudiante.html', cursos=cursos)

# Ruta para procesar la creación de un nuevo estudiante
@estudiantes_bp.route('/estudiantes/create', methods=['POST'])
def create_estudiante():
    "el ID del estudiante es 0 para la validacion del email unico"
    form_data = request.form.to_dict() # Convertimos los datos del formulario a un diccionario
    form_data['id'] = 0 # Asignamos un ID temporal para la validación
    if not Estudiante.validate_estudiante(form_data):
        cursos = Curso.get_all()  # vuelve a cargar los cursos si la validación falla
        return render_template('nuevo_estudiante.html, cursos=cursos, form_data=request.form)')
    
    Estudiante.save(request.form)
    flash("Estudiante creado con éxito.", "estudiante_success")
    return redirect(url_for('cursos.index'))  # Redirige a la pagina de cursos

# Ruta para mostrar el formulario de edición de un estudiante
@estudiantes_bp.route('/estudiantes/<int:estudiante_id>/edit')
def edit_estudiante(estudiante_id):
    estudiante = Estudiante.get_one(estudiante_id)
    if not estudiante:
        flash("Estudiante no encontrado.", "estudiante_error")
        return redirect(url_for('cursos.index')) #0 a una pagina de error
    
    cursos = Curso.get_all() # Necesitamos los cursos para el dropdown
    return render_template('editar_estudiante.html', estudiante=estudiante, cursos=cursos)

# Ruta para procesar la actualización de un estudiante
@estudiantes_bp.route('/estudiantes/<int:estudiante_id>/update', methods=['POST'])
def update_estudiante(estudiante_id):
    form_data = request.form.to_dict()
    form_data['id'] = estudiante_id # Asignamos el ID del estudiante para la validación
    if not Estudiante.validate_estudiante(form_data):
        cursos = Curso.get_all()
        estudiante = Estudiante.get_one(estudiante_id)
        return render_template('editar_estudiante.html', estudiante=estudiante, cursos=cursos, form_data=request.form)
    
    data = {
        'id': estudiante_id,
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email'],
        'curso_id': request.form['curso_id'] if 'curso_id' in request.form else None # Maneja el caso en que el estudiante no pertenezca a un curso
    }

    Estudiante.update(data)
    flash("Estudiante actualizado con éxito.", "estudiante_success")
    return redirect(url_for('cursos.show_curso', curso_id=request.form['curso_id']))  # Redirige al curso del estudiante

# Ruta para eliminar un estudiante
@estudiantes_bp.route('/estudiantes/<int:estudiante_id>/delete', methods=['POST'])
def delete_estudiante(estudiante_id):
    estudiante = Estudiante.get_one(estudiante_id)
    if not estudiante:
        flash("Estudiante no encontrado.", "estudiante_error")
        return redirect(url_for('cursos.index'))
    curso_id_redirecion = estudiante.curso_id # Guardamos el ID del curso para redirigir después de eliminar
    if Estudiante.delete(estudiante_id):
        flash("Estudiante eliminado con éxito.", "estudiante_success")
    else:
        flash("Error al eliminar el estudiante.", "estudiante_error")
    
    if curso_id_redirecion:
        return redirect(url_for('cursos.show_curso', curso_id=curso_id_redirecion))
    else:
        return redirect(url_for('cursos.index'))