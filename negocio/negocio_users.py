"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url
from auxiliares.utilidades import respuesta_exitosa, formatear_direccion


def _armar_usuario(name, username, email, address, phone, website, company):
    """Arma el cuerpo JSON de un usuario (address y company son objetos anidados)."""
    return {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(users_url, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Dirección',
                             'Teléfono', 'Sitio web', 'Empresa']
        tabla.max_width = {'Dirección': 35, 'Empresa': 20, 'Email': 30}

        for item in respuesta.json():
            tabla.add_row([item['id'], item['name'], item['username'], item['email'],
                           formatear_direccion(item['address']), item['phone'],
                           item['website'], item['company']['name']])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print(f'No se pudieron obtener los usuarios (HTTP {respuesta.status_code}).')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    try:
        respuesta = requests.get(f'{users_url}/{user_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id} (HTTP {respuesta.status_code}).')

    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario con los datos indicados."""
    usuario = _armar_usuario(name, username, email, address, phone, website, company)
    try:
        respuesta = requests.post(users_url, json=usuario, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo crear el usuario (HTTP {respuesta.status_code}).')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    usuario = _armar_usuario(name, username, email, address, phone, website, company)
    try:
        respuesta = requests.put(f'{users_url}/{user_id}', json=usuario, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el usuario (HTTP {respuesta.status_code}).')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    try:
        respuesta = requests.delete(f'{users_url}/{user_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el usuario (HTTP {respuesta.status_code}).')
