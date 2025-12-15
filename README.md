# Gestor de Tareas (Django en Memoria)

Aplicación web para gestionar tareas (CRUD) utilizando Django. Las tareas se almacenan en una estructura de datos en memoria (lista de diccionarios) mientras que la autenticación de usuarios utiliza la base de datos SQLite por defecto.

## Características

* Registro y Autenticación de Usuarios (Login/Logout).
* Gestión de Tareas: Crear, Listar, Ver Detalle y Eliminar.
* Privacidad: Cada usuario solo puede ver y gestionar sus propias tareas.
* Interfaz responsiva utilizando Bootstrap 5.

## Requisitos

* Python 3.x
* Django

## Instalación y Ejecución

1.  **Clonar el repositorio** o descargar la carpeta.
2.  **Crear un entorno virtual:**
    ```bash
    python -m venv env
    ```
3.  **Activar el entorno:**
    * Windows: `.\env\Scripts\Activate`
    * Mac/Linux: `source env/bin/activate`
4.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Aplicar migraciones** (necesario para el sistema de usuarios):
    ```bash
    python manage.py migrate
    ```
6.  **Crear un superusuario** (opcional, para probar):
    ```bash
    python manage.py createsuperuser
    ```
7.  **Ejecutar el servidor:**
    ```bash
    python manage.py runserver
    ```

## Nota Importante sobre Persistencia

Este proyecto utiliza almacenamiento **en memoria** para las tareas. 
**Importante:** Si el servidor se reinicia, la lista de tareas se vaciará. Los usuarios registrados sí permanecerán guardados en la base de datos SQLite.