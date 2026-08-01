💈 BarberFlow — API Backend :
 Autor: Renato(elpapu:v)

API REST para la gestión integral y agendamiento de reservas en barberías.

Tecnologías Utilizadas

* FastAPI — Framework web asíncrono y de alto rendimiento.
* PostgreSQL — Base de datos relacional.
* SQLAlchemy & Asyncpg — ORM asíncrono.
* Docker & Docker Compose — Contenedorización de la base de datos.
* JWT & Bcrypt** — Autenticación segura y encriptación de contraseñas.

📋 Características Principales

* Gestión de Usuarios y Roles: Clientes, Barberos y Administradores.
* Gestión de Servicios: Creación de servicios con precios y duraciones personalizadas.
* Algoritmo de Agendamiento: Cálculo automático de hora de término (`end_time`).
* Validación Anti-Solapamiento: Bloqueo de cruces de agenda para un mismo barbero.
* Rutas Protegidas: Autorización por tokens Bearer (JWT).

   Ejecución Local

1. Clonar repositorio:
   ```bash
   git clone [https://github.com/Renato623/barberflow-backend.git](https://github.com/Renato623/barberflow-backend.git)
   cd barberflow-backend
