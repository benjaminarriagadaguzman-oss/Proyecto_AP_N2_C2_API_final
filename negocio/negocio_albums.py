"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url
from auxiliares.utilidades import respuesta_exitosa


def get_albums(tabla: PrettyTable):
    """Carga álbumes en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(albums_url, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título']
        tabla.max_width = {
        'Id': 10,
        'Id Usuario': 10,
        'Título': 60
        }

        for item in respuesta.json():
            tabla.add_row([item['id'], item['userId'], item['title']])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió álbumes.')
    else:
        print(f'No se pudieron obtener álbumes (HTTP {respuesta.status_code}).')

    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve el álbum por su ID."""
    try:
        respuesta = requests.get(f'{albums_url}/{album_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió el álbum {album_id}.')
    else:
        print(f'No se pudo obtener el álbum {album_id} (HTTP {respuesta.status_code}).')

    return None


def post_albums(user_id, title):
    """Crea un álbum con los datos indicados."""
    album = {
        'userId': user_id,
        'title': title
    }
    try:
        respuesta = requests.post(albums_url, json=album, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Álbum creado con éxito:')
        if respuesta.content:
            print(f'Info del álbum: {respuesta.json()}')
    else:
        print(f'No se pudo crear el álbum (HTTP {respuesta.status_code}).')


def update_album(album_id, user_id, title):
    """Actualiza los datos del álbum indicado."""
    album = {
        'userId': user_id,
        'title': title
    }
    try:
        respuesta = requests.put(f'{albums_url}/{album_id}', json=album, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Álbum actualizado con éxito:')
        if respuesta.content:
            print(f'Info del álbum: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el álbum (HTTP {respuesta.status_code}).')


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    try:
        respuesta = requests.delete(f'{albums_url}/{album_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print(f'Álbum {album_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el álbum (HTTP {respuesta.status_code}).')
