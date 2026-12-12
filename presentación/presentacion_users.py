"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares import (
    solicitar_id,
    solicitar_texto,
    solicitar_email,
    formatear_direccion,
    formatear_empresa
)
from negocio import get_users, get_user_by_id, post_users, update_user, delete_user

ID_MAXIMO = 10


def _solicitar_datos_usuario(prefijo=''):
    """Solicita los campos de un usuario, incluidos los objetos anidados."""
    nombre = solicitar_texto(f'{prefijo}Nombre completo: ')
    usuario = solicitar_texto(f'{prefijo}Nombre de usuario: ')
    email = solicitar_email(f'{prefijo}Email: ')
    telefono = solicitar_texto(f'{prefijo}Teléfono: ')
    sitio_web = solicitar_texto(f'{prefijo}Sitio web: ')

    print('-- Dirección --')
    direccion = {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Suite / Depto: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: ')
    }

    print('-- Empresa --')
    empresa = {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan de la empresa: ')
    }

    return nombre, usuario, email, direccion, telefono, sitio_web, empresa


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_users(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = solicitar_id('del usuario', ID_MAXIMO)
    item = get_user_by_id(id_user)
    if item is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Teléfono', 'Sitio web']
    tabla.add_row([item['id'], item['name'], item['username'], item['email'],
                   item['phone'], item['website']])
    print(tabla)
    print(f"Dirección: {formatear_direccion(item['address'])}")
    print(f"Empresa:   {formatear_empresa(item['company'])}")


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    post_users(*_solicitar_datos_usuario())


def actualizar_user():
    """Solicita los datos del usuario y actualiza sus campos."""
    id_user = solicitar_id('del usuario', ID_MAXIMO)
    update_user(id_user, *_solicitar_datos_usuario('Nuevo '))


def eliminar_user():
    """Solicita el ID del usuario y lo elimina."""
    id_user = solicitar_id('del usuario', ID_MAXIMO)
    delete_user(id_user)
