# Mi Blog — Proyecto Django

Proyecto web desarrollado con Django siguiendo el patrón MVT (Model-View-Template).

## Requisitos

- Python 3.10+
- Django 6.x

## Instalación

```bash
# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install django

# Aplicar migraciones
python manage.py migrate

# Iniciar el servidor
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

## Orden para probar las funcionalidades

### 1. Crear un Autor
- Ir a **Nuevo Autor** en la barra de navegación (o http://127.0.0.1:8000/crear-autor/)
- Completar nombre, biografía y email
- Hacer clic en "Crear Autor"

### 2. Crear una Categoría
- Ir a **Nueva Categoría** en la barra de navegación (o http://127.0.0.1:8000/crear-categoria/)
- Completar nombre y descripción
- Hacer clic en "Crear Categoría"

### 3. Crear un Post
- Ir a **Nuevo Post** en la barra de navegación (o http://127.0.0.1:8000/crear-post/)
- Completar título, contenido, seleccionar un autor y una categoría (creados previamente)
- Hacer clic en "Publicar Post"
- El post aparecerá en la página de inicio

### 4. Buscar Posts
- Ir a **Buscar** en la barra de navegación (o http://127.0.0.1:8000/buscar/)
- Escribir un término de búsqueda (busca por título del post)
- Hacer clic en "Buscar"
- Se mostrarán los posts que contengan el término en el título

## Estructura del proyecto

```
proyecto-aaron/
├── blog/                    # App principal
│   ├── models.py            # 3 modelos: Autor, Categoria, Post
│   ├── forms.py             # Formularios para cada modelo + búsqueda
│   ├── views.py             # Vistas (lógica de negocio)
│   ├── urls.py              # Rutas de la app
│   └── admin.py             # Registro en panel admin
├── templates/blog/          # Templates HTML
│   ├── base.html            # Template base (herencia)
│   ├── inicio.html          # Página de inicio
│   ├── crear_autor.html     # Formulario de autor
│   ├── crear_categoria.html # Formulario de categoría
│   ├── crear_post.html      # Formulario de post
│   └── buscar.html          # Búsqueda de posts
├── proyecto_blog/           # Configuración del proyecto
│   ├── settings.py
│   └── urls.py
├── manage.py
└── README.md
```

## Funcionalidades implementadas

| Requisito | Ubicación |
|---|---|
| Patrón MVT | `blog/models.py`, `blog/views.py`, `templates/blog/` |
| Herencia de HTML | `base.html` → todas las páginas usan `{% extends "blog/base.html" %}` |
| 3 clases en models | `Autor`, `Categoria`, `Post` en `blog/models.py` |
| Formulario por modelo | `crear_autor.html`, `crear_categoria.html`, `crear_post.html` |
| Búsqueda en BD | `buscar.html` — busca posts por título |
