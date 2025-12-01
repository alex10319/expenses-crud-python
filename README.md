# Backend – Prueba Técnica Full Stack (Expenses CRUD)

Este repositorio contiene el backend en Django + Django REST Framework para la prueba técnica de Full Stack.
El objetivo es exponer una pequeña API REST para administrar expenses (gastos) con operaciones CRUD y un endpoint de resumen.

La estructura del proyecto ya está armada y todos los endpoints existen, pero quedan por implementar la lógica interna en las vistas (views.py).

---

# Objetivo de la prueba técnica

El objetivo de esta prueba es que completes la lógica interna de los endpoints del módulo Expenses, implementando:

- Listado de gastos

- Creación de nuevos gastos

- Actualización parcial

- Eliminación

- Cálculo del resumen general (opcional)

El repositorio ya incluye toda la estructura armada (modelo, rutas, vistas y serializadores).
Tu tarea es finalizar los endpoints usando Django ORM y Django REST Framework, asegurando que funcionen correctamente con el frontend.

---

# Requisitos

Para correr este proyecto necesitás:

- Python 3.10+ (probado con Python 3.14)

- pip (incluido con Python)

- Virtualenv (opcional pero recomendado)

---

# Instalación

- Crear y activar un entorno virtual (opcional pero recomendado)

```bash
python -m venv venv
.\venv\Scripts\activate      # En Windows
source venv/bin/activate     # En Linux/Mac
```

- Instalar dependencias

```bash
pip install -r requirements.txt
```

- Aplicar migraciones

```bash
python manage.py migrate
```

- Iniciar el servidor

```bash
python manage.py runserver
```

- El backend quedará levantado en:

```bash
http://localhost:8000
```