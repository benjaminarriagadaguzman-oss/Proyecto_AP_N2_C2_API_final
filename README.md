# Proyecto: API JSONPlaceholder (Eva04)

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com) y ofrece el flujo CRUD completo (GET todos, GET por ID, POST, PUT, DELETE) para los seis grupos de datos. Basada en el repositorio [baileytorch/IEC_N2_C2_API](https://github.com/baileytorch/IEC_N2_C2_API), donde solo `posts` estaba implementado.

## Contenido

1. [Requisitos](#requisitos)
2. [Instalación](#instalación)
3. [Ejecución](#ejecución)
4. [Guía de uso](#guía-de-uso)
5. [Datos que solicita cada grupo](#datos-que-solicita-cada-grupo)
6. [Validaciones y manejo de errores](#validaciones-y-manejo-de-errores)
7. [Estructura del proyecto](#estructura-del-proyecto)
8. [Solución de problemas](#solución-de-problemas)

---

## Requisitos

- Python 3.8 o superior
- Conexión a internet
- Librerías `requests` y `prettytable` (se instalan con `requirements.txt`)

## Instalación

1. Clonar el repositorio y entrar a la carpeta:

```bash
git clone https://github.com/benjaminarriagadaguzman-oss/Proyecto_AP_N2_C2_API_final.git
cd Proyecto_AP_N2_C2_API_final
```

2. Crear y activar un entorno virtual.

   **Linux / macOS**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows (PowerShell)**

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   Cuando el entorno está activo, la terminal muestra `(.venv)` al inicio de la línea.

3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Desde la carpeta del proyecto, con el entorno activado:

```bash
python main.py
```

Cada vez que se abra una terminal nueva hay que volver a activar el entorno (`source .venv/bin/activate`) antes de ejecutar.

## Guía de uso

### Menú principal

Al iniciar se muestra la lista de grupos de datos:

```
=== Menú principal ===
1. posts
2. comments
3. albums
4. photos
5. todos
6. users
0. Salir
Seleccione el grupo de datos [0-6]:
```

Se escribe el número del grupo y se presiona Enter. La opción `0` cierra la aplicación.

### Submenú de cada grupo

Todos los grupos tienen las mismas operaciones:

| Opción | Método HTTP | Qué hace |
| --- | --- | --- |
| 1 | GET | Muestra todos los registros en una tabla |
| 2 | GET | Pide un ID y muestra ese registro |
| 3 | POST | Pide los datos y crea un registro de prueba |
| 4 | PUT | Pide un ID y los datos nuevos, y actualiza el registro |
| 5 | DELETE | Pide un ID y elimina el registro |
| 6 | — | Vuelve al menú principal |

### Ejemplo de uso: consultar una tarea

1. En el menú principal, escribir `5` (todos).
2. En el submenú, escribir `2` (GET por ID).
3. Escribir un ID entre 1 y 200, por ejemplo `10`.
4. La aplicación muestra la tarea en una tabla y vuelve al submenú.
5. Escribir `6` para volver al menú principal, o `0` desde allí para salir.

> **Importante:** JSONPlaceholder es una API de demostración. POST, PUT y DELETE devuelven respuestas de ejemplo (con un `id` simulado), pero los cambios **no se guardan** de forma permanente.

## Datos que solicita cada grupo

| Grupo | Recurso | Rango de IDs | Datos pedidos en POST y PUT |
| --- | --- | --- | --- |
| posts | `/posts` | 1-100 | ID de usuario (1-10), título, contenido |
| comments | `/comments` | 1-500 | ID del post (1-100), nombre, email, contenido |
| albums | `/albums` | 1-100 | ID de usuario (1-10), título |
| photos | `/photos` | 1-5000 | ID del álbum (1-100), título, URL, URL de la miniatura |
| todos | `/todos` | 1-200 | ID de usuario (1-10), título, completada (`s` o `n`) |
| users | `/users` | 1-10 | Nombre, usuario, email, teléfono, sitio web, dirección (calle, suite, ciudad, código postal) y empresa (nombre, eslogan) |

Notas:

- En `todos`, el campo `completed` se ingresa como `s` (sí) o `n` (no) y se envía como valor booleano.
- En `users`, `address` y `company` se envían como objetos anidados. Al consultar un usuario por ID se muestran además la dirección y la empresa completas.
- El GET general de `photos` devuelve 5000 filas, por lo que puede tardar unos segundos en mostrarse.

## Validaciones y manejo de errores

- Los IDs deben ser números enteros dentro del rango del grupo. Si se ingresa texto, `0` o un número fuera de rango, la aplicación avisa y vuelve a pedir el dato.
- Los campos de texto no pueden quedar vacíos.
- El email debe tener un formato válido (`algo@dominio.ext`).
- Una respuesta HTTP se considera exitosa si su código está en el rango 2xx (`200 <= status_code < 300`).
- Si la API responde con un código de error, se informa el código en pantalla. Si no hay conexión, se muestra "Error de conexión" y la aplicación sigue funcionando.

## Estructura del proyecto

```
.
├── main.py                       Punto de entrada
├── requirements.txt              Dependencias
├── auxiliares/
│   ├── urls.py                   URLs de los recursos de la API
│   ├── menus.py                  Opciones del menú principal
│   └── utilidades.py             Validación de entradas y respuestas 2xx
├── negocio/
│   └── negocio_<grupo>.py        Solicitudes HTTP (requests) de cada grupo
└── presentación/
    ├── menu_api.py               Menú principal y submenús
    └── presentacion_<grupo>.py   Entradas del usuario y tablas de cada grupo
```

La aplicación sigue una separación en capas: `presentación` interactúa con el usuario, `negocio` envía las solicitudes y procesa las respuestas, y `auxiliares` reúne las utilidades compartidas.

## Solución de problemas

| Problema | Causa probable | Solución |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'prettytable'` | Las dependencias no están instaladas en el Python que se está usando | Activar el entorno virtual e instalar con `pip install -r requirements.txt` |
| El botón ▶ de VS Code falla pero `python main.py` funciona | VS Code usa otro intérprete | `Ctrl + Shift + P` → *Python: Select Interpreter* → elegir el de `.venv` |
| `error: externally-managed-environment` | Python del sistema protegido (Linux) | Usar un entorno virtual como se indica en la instalación |
| `Error de conexión` | Sin internet o la API no responde | Revisar la conexión e intentar de nuevo |
| La tabla se ve desordenada | Terminal demasiado angosta | Ampliar la ventana de la terminal |
