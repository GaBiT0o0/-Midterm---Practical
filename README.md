# API de Autenticación Segura con FastAPI y SQLModel

## Descripción

Este proyecto consiste en la implementación de una API de autenticación segura utilizando Python, FastAPI y SQLModel. El sistema permite registrar y autenticar usuarios aplicando mecanismos modernos de seguridad para proteger las contraseñas mediante Hashing, Salting y Peppering.

La práctica fue desarrollada para la materia **Fundamentos de la Seguridad de los Sistemas Informáticos y de la Información** de la carrera de Ingeniería en Sistemas de la Información.

---

# Tecnologías Utilizadas

- Python
- FastAPI
- SQLModel
- SQLite
- bcrypt
- python-dotenv

---

# Objetivo

Desarrollar un sistema de autenticación seguro implementando:

- Hashing de contraseñas
- Salt automático
- Pepper mediante variables de entorno
- Persistencia en SQLite
- Registro y autenticación de usuarios

---

# Estructura del Proyecto

```text
MidtermPractical/
│
├── main.py
├── database.py
├── models.py
├── security.py
├── .env
├── requirements.txt
└── users.db
