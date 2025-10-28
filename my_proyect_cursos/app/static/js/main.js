// JavaScript básico para el sistema de cursos

// Función para confirmar eliminación
function confirmarEliminacion(mensaje) {
    return confirm(mensaje || '¿Estás seguro de que quieres eliminar este elemento?');
}

// Función para mostrar/ocultar mensajes de alerta después de 5 segundos
function ocultarAlertas() {
    const alertas = document.querySelectorAll('.alert');
    alertas.forEach(function(alerta) {
        setTimeout(function() {
            alerta.style.opacity = '0';
            setTimeout(function() {
                alerta.style.display = 'none';
            }, 300);
        }, 5000);
    });
}

// Validación básica de formularios
function validarFormulario(formulario) {
    const campos = formulario.querySelectorAll('input[required], textarea[required], select[required]');
    let esValido = true;
    
    campos.forEach(function(campo) {
        if (!campo.value.trim()) {
            campo.style.borderColor = '#dc3545';
            esValido = false;
        } else {
            campo.style.borderColor = '#444444';
        }
    });
    
    return esValido;
}

// Función para validar email
function validarEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

// Función para limpiar formulario
function limpiarFormulario(formulario) {
    const campos = formulario.querySelectorAll('input, textarea, select');
    campos.forEach(function(campo) {
        if (campo.type !== 'submit' && campo.type !== 'button') {
            campo.value = '';
            campo.style.borderColor = '#444444';
        }
    });
}

// Ejecutar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    // Ocultar alertas automáticamente
    ocultarAlertas();
    
    // Agregar validación a formularios
    const formularios = document.querySelectorAll('form');
    formularios.forEach(function(formulario) {
        formulario.addEventListener('submit', function(e) {
            if (!validarFormulario(formulario)) {
                e.preventDefault();
                alert('Por favor, completa todos los campos requeridos.');
            }
            
            // Validar email específicamente
            const emailField = formulario.querySelector('input[type="email"]');
            if (emailField && emailField.value && !validarEmail(emailField.value)) {
                e.preventDefault();
                alert('Por favor, ingresa un email válido.');
                emailField.style.borderColor = '#dc3545';
            }
        });
    });
    
    // Agregar confirmación a enlaces de eliminación
    const enlacesEliminar = document.querySelectorAll('a[href*="eliminar"], a[href*="delete"]');
    enlacesEliminar.forEach(function(enlace) {
        enlace.addEventListener('click', function(e) {
            if (!confirmarEliminacion()) {
                e.preventDefault();
            }
        });
    });
    
    // Agregar confirmación a botones de eliminación
    const botonesEliminar = document.querySelectorAll('.btn-danger');
    botonesEliminar.forEach(function(boton) {
        if (boton.textContent.toLowerCase().includes('eliminar') || 
            boton.textContent.toLowerCase().includes('borrar')) {
            boton.addEventListener('click', function(e) {
                if (!confirmarEliminacion()) {
                    e.preventDefault();
                }
            });
        }
    });
    
    // Mejorar la experiencia de usuario con focus en campos
    const camposInput = document.querySelectorAll('input, textarea, select');
    camposInput.forEach(function(campo) {
        campo.addEventListener('focus', function() {
            this.style.borderColor = '#4a90e2';
        });
        
        campo.addEventListener('blur', function() {
            if (this.value.trim()) {
                this.style.borderColor = '#28a745';
            } else {
                this.style.borderColor = '#444444';
            }
        });
    });
});

// Función para mostrar loading en botones
function mostrarLoading(boton, texto) {
    const textoOriginal = boton.textContent;
    boton.textContent = texto || 'Cargando...';
    boton.disabled = true;
    
    return function() {
        boton.textContent = textoOriginal;
        boton.disabled = false;
    };
}

// Función para mostrar notificaciones simples
function mostrarNotificacion(mensaje, tipo) {
    const notificacion = document.createElement('div');
    notificacion.className = `alert alert-${tipo || 'info'}`;
    notificacion.textContent = mensaje;
    notificacion.style.position = 'fixed';
    notificacion.style.top = '20px';
    notificacion.style.right = '20px';
    notificacion.style.zIndex = '1000';
    notificacion.style.minWidth = '250px';
    
    document.body.appendChild(notificacion);
    
    setTimeout(function() {
        notificacion.style.opacity = '0';
        setTimeout(function() {
            document.body.removeChild(notificacion);
        }, 300);
    }, 3000);
}
