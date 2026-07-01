from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from modules.tarea.tarea_schema import TareasCreate, TareasResponse
from modules.tarea.tarea_service import TareaService

router = APIRouter(prefix="/tareas", tags=["Tareas"])

@router.get("/", response_model=list[dict], status_code=status.HTTP_200_OK)
async def read_tareas(db: AsyncSession = Depends(get_db)):
    service = TareaService(db)
    return await service.get_all_tareas()

@router.post("/", response_model=TareasResponse, status_code=status.HTTP_201_CREATED)
async def add_tarea(tarea_in: TareasCreate, db: AsyncSession = Depends(get_db)):
    service = TareaService(db)
    return await service.create_tarea(tarea_in)