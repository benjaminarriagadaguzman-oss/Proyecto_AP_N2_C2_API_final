# Proyecto: API JSONPlaceholder (Eva04)

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com) y ofrece el flujo CRUD completo (GET todos, GET por ID, POST, PUT, DELETE) para los seis grupos de datos. Basada en el repositorio [baileytorch/IEC_N2_C2_API](https://github.com/baileytorch/IEC_N2_C2_API), donde solo `posts` estaba implementado.

## Ejecutar

```bash
python -m pip install -r requirements.txt
python main.py
```

## Grupos implementados

| Grupo | Recurso | Rango de IDs validado | Notas |
| --- | --- | --- | --- |
| posts | `/posts` | 1-100 | Ejemplo original |
| comments | `/comments` | 1-500 | Valida formato de email |
| albums | `/albums` | 1-100 | |
| photos | `/photos` | 1-5000 | El GET general devuelve 5000 filas |
| todos | `/todos` | 1-200 | `completed` booleano (s/n) |
| users | `/users` | 1-10 | `address` y `company` son objetos anidados |

## Estructura

```
auxiliares/    urls, menús y utilidades (validación de entradas, respuesta 2xx)
negocio/       negocio_<grupo>.py: solicitudes HTTP con requests
presentación/  presentacion_<grupo>.py y menu_api.py: interacción con el usuario
main.py        punto de entrada
```

Una respuesta se considera exitosa si `200 <= status_code < 300`. Los errores de conexión y los códigos HTTP de error se informan sin detener el programa. JSONPlaceholder simula POST, PUT y DELETE: los cambios no se guardan.
