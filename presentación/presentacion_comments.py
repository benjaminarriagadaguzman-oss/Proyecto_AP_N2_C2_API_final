"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares import solicitar_entero, solicitar_id, solicitar_texto, solicitar_email
from negocio import get_comments, get_comment_by_id, post_comments, update_comment, delete_comment

ID_MAXIMO = 500


def obtener_comments():
    """Consulta comentarios en negocio y las muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_comments(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = solicitar_id('del comentario', ID_MAXIMO)
    item = get_comment_by_id(id_comment)
    if item is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Email', 'Contenido']
    tabla.max_width = {'Contenido': 100}
    tabla.add_row([item['id'], item['postId'], item['name'], item['email'], item['body']])
    print(tabla)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    post_id = solicitar_entero('Ingrese ID del post [1-100]: ', 1, 100)
    name = solicitar_texto('Nombre del comentario: ')
    email = solicitar_email('Email: ')
    body = solicitar_texto('Contenido del comentario: ')

    post_comments(post_id, name, email, body)


def actualizar_comment():
    """Solicita los datos del comentario y actualiza sus campos."""
    id_comment = solicitar_id('del comentario', ID_MAXIMO)
    post_id = solicitar_entero('Ingrese ID del post [1-100]: ', 1, 100)
    name = solicitar_texto('Nuevo nombre del comentario: ')
    email = solicitar_email('Nuevo email: ')
    body = solicitar_texto('Nuevo contenido del comentario: ')

    update_comment(id_comment, post_id, name, email, body)


def eliminar_comment():
    """Solicita el ID del comentario y lo elimina."""
    id_comment = solicitar_id('del comentario', ID_MAXIMO)
    delete_comment(id_comment)
