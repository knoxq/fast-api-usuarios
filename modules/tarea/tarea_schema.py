from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class TareasBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=50, description="Nombre de la tarea")
    description: Optional[str] = Field(None, max_length=80, description="Descripción de la tarea")
    estado: Optional[str] = Field("pendiente", description="Estado de la tarea (pendiente, en progreso, completada)")


class TareasCreate(TareasBase):
    id_responsable: int = Field(..., gt=0, description="ID del responsable de la tarea")
    fecha_vencimiento: Optional[str] = Field(None, description="Fecha de vencimiento de la tarea (formato YYYY-MM-DD)")

class TareasResponse(TareasBase):
    id: int
    id_responsable: int
    fecha_vencimiento: Optional[str]

    model_config = ConfigDict(from_attributes=True)