"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url
from auxiliares.utilidades import respuesta_exitosa


def get_photos(tabla: PrettyTable):
    """Carga fotos en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(photos_url, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
        tabla.max_width = {
        'Id': 10,
        'Id Álbum': 100,
        'Título': 40,
        'URL': 40,
        'URL miniatura': 40
        }

        for item in respuesta.json():
            tabla.add_row([item['id'], item['albumId'], item['title'], item['url'], item['thumbnailUrl']])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        print(f'No se pudieron obtener fotos (HTTP {respuesta.status_code}).')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve la foto por su ID."""
    try:
        respuesta = requests.get(f'{photos_url}/{photo_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        print(f'No se pudo obtener la foto {photo_id} (HTTP {respuesta.status_code}).')

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea una foto con los datos indicados."""
    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    try:
        respuesta = requests.post(photos_url, json=photo, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Foto creada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo crear la foto (HTTP {respuesta.status_code}).')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de la foto indicada."""
    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    try:
        respuesta = requests.put(f'{photos_url}/{photo_id}', json=photo, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Foto actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar la foto (HTTP {respuesta.status_code}).')


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    try:
        respuesta = requests.delete(f'{photos_url}/{photo_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print(f'Foto {photo_id} eliminada con éxito.')
    else:
        print(f'No se pudo eliminar la foto (HTTP {respuesta.status_code}).')
