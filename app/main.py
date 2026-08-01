from contextlib import asynccontextmanager
from app.routers import appointments, auth, services, users
from fastapi import FastAPI
from .database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(
    title="BarberFlow API",
    description="API REST para gestión de reservas y servicios de barbería",
    version="1.0.0",
    lifespan=lifespan,
)

# Módulos del sistema
app.include_router(auth.router)
app.include_router(services.router)
app.include_router(users.router)
app.include_router(appointments.router)


@app.get("/")
def read_root():
    return {"status": "online", "message": "Bienvenido a la API de BarberFlow 💈"}