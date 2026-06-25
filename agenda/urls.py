from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.inicio,
        name='inicio'
    ),

    path(
        'contactos/',
        views.contactos_lista,
        name='contactos_lista'
    ),

    path(
        'contactos/crear/',
        views.contacto_crear,
        name='contacto_crear'
    ),

    path(
        'contactos/<int:pk>/editar/',
        views.contacto_editar,
        name='contacto_editar'
    ),

    path(
        'contactos/<int:pk>/eliminar/',
        views.contacto_eliminar,
        name='contacto_eliminar'
    ),
    path(
    'contactos/<int:contacto_id>/telefonos/<int:telefono_id>/eliminar/',
    views.telefono_eliminar,
    name='telefono_eliminar'
),
]