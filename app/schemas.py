from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


# --- ESQUEMAS DE USUARIOS ---
class UserBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    role: str = "client"  # 'client', 'barber', 'admin'


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


# --- ESQUEMAS DE SERVICIOS ---
class ServiceBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    duration_minutes: int


class ServiceCreate(ServiceBase):
    pass


class ServiceResponse(ServiceBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


# --- ESQUEMAS DE RESERVAS / CITAS ---
class AppointmentBase(BaseModel):
    client_id: int
    barber_id: int
    service_id: int
    start_time: datetime


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentResponse(AppointmentBase):
    id: int
    end_time: datetime
    status: str  # 'scheduled', 'completed', 'cancelled'

    class Config:
        from_attributes = True