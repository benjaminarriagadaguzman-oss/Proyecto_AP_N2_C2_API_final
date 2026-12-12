"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares import solicitar_entero, solicitar_id, solicitar_texto
from negocio import get_albums, get_album_by_id, post_albums, update_album, delete_album

ID_MAXIMO = 100


def obtener_albums():
    """Consulta álbumes en negocio y las muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_albums(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = solicitar_id('del álbum', ID_MAXIMO)
    item = get_album_by_id(id_album)
    if item is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.max_width = {'Título': 60}
    tabla.add_row([item['id'], item['userId'], item['title']])
    print(tabla)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    user_id = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título del álbum: ')

    post_albums(user_id, title)


def actualizar_album():
    """Solicita los datos del álbum y actualiza sus campos."""
    id_album = solicitar_id('del álbum', ID_MAXIMO)
    user_id = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Nuevo título del álbum: ')

    update_album(id_album, user_id, title)


def eliminar_album():
    """Solicita el ID del álbum y lo elimina."""
    id_album = solicitar_id('del álbum', ID_MAXIMO)
    delete_album(id_album)
