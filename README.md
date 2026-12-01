
# Python Intermedio - Trabajo Final


## 1. Descripción del proyecto

Aplicación de escritorio desarrollada en Python, utilizando CustomTkinter para la interfaz gráfica y un backend para la gestión de datos y lógica de negocio.

El proyecto está organizado mediante una arquitectura MVC en el backend y una estructura modular en el frontend.


## 2. Tecnologías utilizadas

-   Python 3.10 o superior.
-   CustomTkinter: desarrollo de la interfaz gráfica.
-   FastAPI: desarrollo de la API REST.
-   Uvicorn: servidor ASGI.
-   Pydantic: validación de datos.
-   Requests: comunicación entre frontend y backend.


## 3. Estructura del proyecto

```
PythonIntermedio - Trabajo Final/
│
├── app/
│   ├── controllers/
│   │   └── product_controller.py
│   │
│   ├── models/
│   │   ├── customer.py
│   │   ├── product.py
│   │   └── sale.py
│   │
│   ├── routes/
│   │   ├── customer_routes.py
│   │   ├── product_routes.py
│   │   └── sale_routes.py
│   │
│   ├── views/
│   │   ├── customer_schema.py
│   │   ├── product_schema.py
│   │   └── sale_schema.py
│   │
│   └── database.py
│
├── frontend/
│   ├── components/
│   │   ├── cards.py
│   │   ├── forms.py
│   │   └── sidebar.py
│   │
│   ├── services/
│   │   ├── customer_service.py
│   │   ├── product_service.py
│   │   └── sale_service.py 
│   │
│   ├── views/
│   │   ├── customer_view.py
│   │   ├── product_view.py
│   │   └── sale_view.py 
│   │
│   ├── api_service.py
│   ├── app.py
│   └── config.py
│
├── launcher.py
├── main.py
├── run_gui.py
└── requirements.txt
```

### Backend

Implementado siguiendo el patrón MVC:

-   `controllers/`: lógica de control y procesamiento de solicitudes.
-   `models/`: modelos y estructuras de datos.
-   `routes/`: definición de rutas y endpoints.
-   `views/`: vistas o esquemas de respuesta del backend.
-   `database.py`: conexión y operaciones con la base de datos.

Las validaciones de datos se realizan mediante Pydantic.

### Frontend

Interfaz gráfica desarrollada con CustomTkinter:

-   `components/`: componentes reutilizables (cards, forms y sidebar).
-   `services/`: comunicación con el backend mediante requests.
-   `views/`: pantallas de la aplicación.
-   `config.py`: configuración del frontend.
-   `app.py`: inicialización y organización de la interfaz gráfica.

### Archivos principales

-   `main.py`: punto de entrada del servidor.
-   `run_gui.py`: lanzador de la aplicación de escritorio.
-   `launcher.py`: ejecutor de la aplicación completa.
-   `requirements.txt`: dependencias necesarias para ejecutar el proyecto.


## 4. Requisitos previos

Antes de ejecutar el proyecto, se necesita:

-   Python 3.10 o superior.
-   pip (administrador de paquetes de Python).
-   Git (opcional, para clonar el repositorio).
-   Un editor de código (recomendado: Visual Studio Code).


## 5. Instalación del proyecto

Clonar el repositorio:

```
git clone https://github.com/Franco-Orellana/TrabajoFinal-Tecno3FPythonIntermedio.git
```

Ingresar a la carpeta:

```
cd PythonIntermedio - Trabajo Final
```


## 6. Configuración del entorno virtual

Crear el entorno virtual:

```
python -m venv venv
```

Activar el entorno virtual:

**Windows:**

```
venv\Scripts\activate
```

**Linux / macOS:**

```
source venv/bin/activate
```


## 7. Instalación de dependencias

Actualizar pip:

```
python -m pip install --upgrade pip
```

Instalar las dependencias del proyecto:

```
pip install -r requirements.txt
```


## 8. Ejecución completa de la aplicación

El proyecto cuenta con un archivo principal llamado `launcher.py`, que funciona como lanzador general de la aplicación.

Este archivo se encarga de iniciar automáticamente el backend y el frontend, permitiendo ejecutar el sistema completo desde un único comando.

### Iniciar la aplicación

Desde la carpeta raíz del proyecto, activar el entorno virtual:

**Windows:**

```
venv\Scripts\activate
```

**Linux / macOS:**

```
source venv/bin/activate
```

Ejecutar el lanzador:

```bash
python launcher.py
```

Al ejecutar este comando se iniciarán los componentes necesarios para utilizar la aplicación:

-   **Backend:** inicia el servidor y habilita los endpoints de la API.
-   **Frontend:** inicia la interfaz gráfica desarrollada con CustomTkinter.
-   **Comunicación:** permite que la interfaz gráfica consuma los servicios del backend mediante Requests.

Una vez iniciado el proceso, la aplicación estará lista para utilizarse.

### Ejecución individual de los componentes

En caso de necesitar ejecutar o depurar cada componente por separado, se pueden utilizar los siguientes comandos:

**Backend:**

```
uvicorn main:app --reload
```

**Frontend:**

```
python run_gui.py
```

Estos comandos son alternativas para desarrollo y depuración. Para ejecutar la aplicación completa, se recomienda utilizar `launcher.py`.


## 9. Orden de ejecución

1.  Ingresar a la carpeta raíz del proyecto.
2.  Activar el entorno virtual.
3.  Instalar las dependencias con `pip install -r requirements.txt`, si todavía no se instalaron.
4.  Ejecutar `python launcher.py`.
5.  Esperar a que se inicien el backend y el frontend.
6.  Utilizar la aplicación de escritorio.


## 10. Solución de problemas

**Error de dependencias**

Verificar que el entorno virtual esté activado y ejecutar:

```
pip install -r requirements.txt
```

**Error de conexión con el servidor**

Verificar que Uvicorn esté ejecutándose y que la URL configurada en los servicios del frontend coincida con la dirección del backend.

**Error al iniciar la interfaz gráfica**

Comprobar que CustomTkinter esté instalado:

```
pip install customtkinter
```

**Error al iniciar Uvicorn**

Verificar que el módulo y el objeto de aplicación indicados en el comando correspondan a la implementación real de `main.py`.


## 11. Consideraciones finales

-   El backend y el frontend se ejecutan en procesos independientes.
-   El servidor debe estar activo para que el frontend pueda consumir sus endpoints.
-   Las dependencias se encuentran centralizadas en `requirements.txt`.
-   Se recomienda mantener activado el entorno virtual durante el desarrollo y la ejecución del proyecto.
