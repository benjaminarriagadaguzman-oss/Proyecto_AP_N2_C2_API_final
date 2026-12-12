"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url
from auxiliares.utilidades import respuesta_exitosa, texto_booleano


def get_todos(tabla: PrettyTable):
    """Carga tareas en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(todos_url, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
        tabla.max_width = {
        'Id': 10,
        'Id Usuario': 10,
        'Título': 60,
        'Completada': 10
        }

        for item in respuesta.json():
            tabla.add_row([item['id'], item['userId'], item['title'], texto_booleano(item['completed'])])
    elif respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        print(f'No se pudieron obtener tareas (HTTP {respuesta.status_code}).')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve la tarea por su ID."""
    try:
        respuesta = requests.get(f'{todos_url}/{todo_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        print(f'No se pudo obtener la tarea {todo_id} (HTTP {respuesta.status_code}).')

    return None


def post_todos(user_id, title, completed):
    """Crea una tarea con los datos indicados."""
    todo = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    try:
        respuesta = requests.post(todos_url, json=todo, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Tarea creada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print(f'No se pudo crear la tarea (HTTP {respuesta.status_code}).')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de la tarea indicada."""
    todo = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    try:
        respuesta = requests.put(f'{todos_url}/{todo_id}', json=todo, timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print('Tarea actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar la tarea (HTTP {respuesta.status_code}).')


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    try:
        respuesta = requests.delete(f'{todos_url}/{todo_id}', timeout=15)
    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
        return

    if respuesta_exitosa(respuesta):
        print(f'Tarea {todo_id} eliminada con éxito.')
    else:
        print(f'No se pudo eliminar la tarea (HTTP {respuesta.status_code}).')
