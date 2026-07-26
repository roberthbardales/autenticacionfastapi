# 🚀 Autenticación FastAPI

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.139.0-009688?logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

API REST desarrollada con **FastAPI** como proyecto base para implementar sistemas de autenticación. Actualmente incluye endpoints de prueba y un CRUD básico de productos en memoria.

---

## 📋 Descripción

Esta API proporciona una estructura inicial para desarrollo de servicios backend con FastAPI. Incluye renderizado de plantillas HTML con Jinja2 y endpoints REST para gestión de productos.

> **Nota:** El nombre del proyecto sugiere autenticación con JWT, pero actualmente solo contiene endpoints de demostración. La funcionalidad de autenticación está pendiente de implementación.

---

## 🛠️ Tecnologías

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.10+ | Lenguaje de programación |
| **FastAPI** | 0.139.0 | Framework web asíncrono |
| **Uvicorn** | 0.49.0 | Servidor ASGI |
| **Jinja2** | 3.1.6 | Motor de plantillas HTML |

---

## ✨ Funcionalidades

- **Renderizado de plantillas** — Página HTML dinámica con Jinja2
- **API REST de productos** — Listar y agregar productos (en memoria)
- **Documentación automática** — Swagger UI y ReDoc integrados

---

## 📁 Estructura del Proyecto

```
autenticacionfastapi/
├── main.py              # Aplicación principal y endpoints
├── templates/
│   └── index.html       # Plantilla HTML
├── venv/                # Entorno virtual Python
└── README.md            # Documentación
```

---

## 📦 Requisitos

- Python 3.10 o superior
- pip (gestor de paquetes)

---

## ⚙️ Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/usuario/autenticacionfastapi.git
cd autenticacionfastapi

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instalar dependencias
pip install fastapi uvicorn
```

---

## 🏃 Ejecución en Desarrollo

```bash
uvicorn main:app --reload
```

El servidor estará disponible en:

| URL | Descripción |
|-----|-------------|
| http://localhost:8000/hola | Página de bienvenida (HTML) |
| http://localhost:8000/productos | Listar productos |
| http://localhost:8000/docs | Swagger UI (documentación interactiva) |
| http://localhost:8000/redoc | ReDoc (documentación alternativa) |

---

## 🌐 Endpoints Disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/hola` | Retorna página HTML con mensaje de bienvenida |
| `GET` | `/productos` | Lista todos los productos |
| `POST` | `/productos?nombre=xxx` | Agrega un nuevo producto |

---

## 🚢 Despliegue en Producción

```bash
# Instalar Uvicorn con soporte para producción
pip install uvicorn[standard]

# Ejecutar sin recarga automática
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

> Para despliegue en servicios cloud (AWS, GCP, Azure, Railway, etc.), asegúrate de incluir un archivo `requirements.txt` y configurar el comando de inicio según la plataforma.

---

## 📄 Licencia

Este proyecto está bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

## 👨‍💻 Autor

Desarrollado como proyecto de portafolio para demostrar competencias en desarrollo de APIs con Python y FastAPI.
