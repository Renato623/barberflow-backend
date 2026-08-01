import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# URL de conexión a la base de datos PostgreSQL en Docker
# Formato: postgresql+asyncpg://usuario:password@host:puerto/nombre_db
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql+asyncpg://barber_user:barber_password@localhost:5432/barberflow_db"
)

# Motor asíncrono de SQLAlchemy
engine = create_async_engine(DATABASE_URL, echo=True)

# Fabrica de sesiones para interactuar con la DB
AsyncSessionLocal = async_sessionmaker(
    bind=engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# Clase base para nuestros modelos SQL
class Base(DeclarativeBase):
    pass

# Función de dependencia para obtener la sesión en las rutas
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session