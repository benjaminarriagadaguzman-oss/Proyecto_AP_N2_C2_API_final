"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares import solicitar_entero, solicitar_id, solicitar_texto, solicitar_booleano, texto_booleano
from negocio import get_todos, get_todo_by_id, post_todos, update_todo, delete_todo

ID_MAXIMO = 200


def obtener_todos():
    """Consulta tareas en negocio y las muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_todos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = solicitar_id('de la tarea', ID_MAXIMO)
    item = get_todo_by_id(id_todo)
    if item is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.max_width = {'Completada': 10}
    tabla.add_row([item['id'], item['userId'], item['title'], texto_booleano(item['completed'])])
    print(tabla)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    user_id = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título de la tarea: ')
    completed = solicitar_booleano('¿La tarea está completada?')

    post_todos(user_id, title, completed)


def actualizar_todo():
    """Solicita los datos de la tarea y actualiza sus campos."""
    id_todo = solicitar_id('de la tarea', ID_MAXIMO)
    user_id = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Nuevo título de la tarea: ')
    completed = solicitar_booleano('¿La tarea está completada?')

    update_todo(id_todo, user_id, title, completed)


def eliminar_todo():
    """Solicita el ID de la tarea y la elimina."""
    id_todo = solicitar_id('de la tarea', ID_MAXIMO)
    delete_todo(id_todo)
