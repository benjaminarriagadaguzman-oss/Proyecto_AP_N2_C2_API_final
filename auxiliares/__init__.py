"""Utilidades y constantes auxiliares compartidas por la aplicación."""

from auxiliares.urls import (
    posts_url,
    comments_url,
    albums_url,
    photos_url,
    todos_url,
    users_url
)

from auxiliares.menus import (
    grupos
)

from auxiliares.utilidades import (
    respuesta_exitosa,
    solicitar_entero,
    solicitar_id,
    solicitar_texto,
    solicitar_email,
    solicitar_booleano,
    texto_booleano,
    formatear_direccion,
    formatear_empresa
)
