"""Funciones de ayuda compartidas: validación de respuestas y de entradas."""


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa (2xx)."""
    return 200 <= respuesta.status_code < 300


def solicitar_entero(mensaje, minimo=None, maximo=None):
    """Solicita un entero (opcionalmente dentro de un rango) hasta que sea válido."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if minimo is not None and valor < minimo:
            print(f'El valor debe ser mayor o igual a {minimo}.')
        elif maximo is not None and valor > maximo:
            print(f'El valor debe ser menor o igual a {maximo}.')
        else:
            return valor


def solicitar_id(nombre, maximo):
    """Solicita el ID de un recurso dentro del rango [1-maximo]."""
    return solicitar_entero(f'Ingrese ID de {nombre} [1-{maximo}]: ', 1, maximo)


def solicitar_texto(mensaje):
    """Solicita un texto no vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('El campo no puede estar vacío.')


def solicitar_email(mensaje):
    """Solicita un correo con formato básico válido (algo@dominio.ext)."""
    while True:
        correo = solicitar_texto(mensaje)
        usuario, _, dominio = correo.partition('@')
        if usuario and '.' in dominio and not dominio.startswith('.') and not dominio.endswith('.'):
            return correo
        print('Ingrese un correo electrónico válido.')


def solicitar_booleano(mensaje):
    """Solicita una respuesta s/n y la devuelve como bool."""
    while True:
        respuesta = input(f'{mensaje} [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print("Responda 's' (sí) o 'n' (no).")


def texto_booleano(valor):
    """Convierte un booleano en 'Sí' / 'No' para mostrarlo en tablas."""
    return 'Sí' if valor else 'No'


def formatear_direccion(direccion):
    """Convierte el objeto address de un usuario en una línea de texto."""
    return (f"{direccion.get('street', '')}, {direccion.get('suite', '')}, "
            f"{direccion.get('city', '')} ({direccion.get('zipcode', '')})")


def formatear_empresa(empresa):
    """Convierte el objeto company de un usuario en una línea de texto."""
    return f"{empresa.get('name', '')} - {empresa.get('catchPhrase', '')}"
