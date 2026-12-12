"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares import solicitar_entero, solicitar_id, solicitar_texto
from negocio import get_photos, get_photo_by_id, post_photos, update_photo, delete_photo

ID_MAXIMO = 5000


def obtener_photos():
    """Consulta fotos en negocio y las muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_photos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = solicitar_id('de la foto', ID_MAXIMO)
    item = get_photo_by_id(id_photo)
    if item is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
    tabla.max_width = {'URL miniatura': 40}
    tabla.add_row([item['id'], item['albumId'], item['title'], item['url'], item['thumbnailUrl']])
    print(tabla)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    album_id = solicitar_entero('Ingrese ID del álbum [1-100]: ', 1, 100)
    title = solicitar_texto('Título de la foto: ')
    url = solicitar_texto('URL de la foto: ')
    thumbnail_url = solicitar_texto('URL de la miniatura: ')

    post_photos(album_id, title, url, thumbnail_url)


def actualizar_photo():
    """Solicita los datos de la foto y actualiza sus campos."""
    id_photo = solicitar_id('de la foto', ID_MAXIMO)
    album_id = solicitar_entero('Ingrese ID del álbum [1-100]: ', 1, 100)
    title = solicitar_texto('Nuevo título de la foto: ')
    url = solicitar_texto('Nueva URL de la foto: ')
    thumbnail_url = solicitar_texto('Nueva URL de la miniatura: ')

    update_photo(id_photo, album_id, title, url, thumbnail_url)


def eliminar_photo():
    """Solicita el ID de la foto y la elimina."""
    id_photo = solicitar_id('de la foto', ID_MAXIMO)
    delete_photo(id_photo)
