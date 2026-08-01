from datetime import timedelta
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import and_

from app.database import get_db
from app.models import Appointment, Service, User
from app.schemas import AppointmentCreate, AppointmentResponse
from app.security import get_current_user  # Importamos el protector

router = APIRouter(
    prefix="/appointments",
    tags=["Reservas"]
)

@router.get("/", response_model=List[AppointmentResponse])
async def get_appointments(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Appointment))
    appointments = result.scalars().all()
    return appointments

@router.post("/", response_model=AppointmentResponse, status_code=status.HTTP_201_CREATED)
async def create_appointment(
    appointment_data: AppointmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)  # Exige Token Válido
):
    # 1. Verificar existencia del Cliente
    client_res = await db.execute(select(User).where(User.id == appointment_data.client_id))
    client = client_res.scalars().first()
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"El cliente con ID {appointment_data.client_id} no existe"
        )

    # 2. Verificar existencia del Barbero
    barber_res = await db.execute(select(User).where(User.id == appointment_data.barber_id))
    barber = barber_res.scalars().first()
    if not barber:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"El barbero con ID {appointment_data.barber_id} no existe"
        )

    # 3. Verificar existencia del Servicio
    service_res = await db.execute(select(Service).where(Service.id == appointment_data.service_id))
    service = service_res.scalars().first()
    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"El servicio con ID {appointment_data.service_id} no existe"
        )

    # 4. Calcular hora de término según la duración del servicio
    end_time = appointment_data.start_time + timedelta(minutes=service.duration_minutes)

    # 5. Validación de solapamiento de horarios
    conflict_query = select(Appointment).where(
        and_(
            Appointment.barber_id == appointment_data.barber_id,
            Appointment.status == "scheduled",
            Appointment.start_time < end_time,
            Appointment.end_time > appointment_data.start_time
        )
    )
    conflict_res = await db.execute(conflict_query)
    if conflict_res.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El barbero ya tiene una reserva ocupada en ese horario."
        )

    # 6. Crear la reserva
    new_appointment = Appointment(
        client_id=appointment_data.client_id,
        barber_id=appointment_data.barber_id,
        service_id=appointment_data.service_id,
        start_time=appointment_data.start_time,
        end_time=end_time,
        status="scheduled"
    )

    db.add(new_appointment)
    await db.commit()
    await db.refresh(new_appointment)
    return new_appointment