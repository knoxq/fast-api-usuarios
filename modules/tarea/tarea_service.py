from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from modules.tarea.tarea_schema import TareasCreate
from core.logger import logger
from sqlalchemy.exc import IntegrityError # Importante importar esto

class TareaService:
    def __init__(self, db: AsyncSession)  -> None:
        self.db = db

    async def get_all_tareas(self) ->list[dict]:
        logger.info("SQL Nativo: Consultando todas las tareas.")
        query = text("SELECT id, id_responsable, nombre, descripcion, fecha_vencimiento, responsable, estado FROM tareas ORDER BY id ASC;")
        result = await self.db.execute(query)
        return [dict(row) for row in result.mappings().all()]
    

    async def create_tarea(self, tarea_data: TareasCreate) -> dict:
        logger.info("SQL Nativo: Creando una nueva tarea.")

        query_check = text("SELECT username FROM users WHERE id = :id;")
        result_check = await self.db.execute(query_check, {"id": tarea_data.id_responsable})
        user_record = result_check.mappings().first()

        if not user_record:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Responsable no encontrado.")
        
        nombre_responsable = user_record["username"]

        query = text("""
            INSERT INTO tareas (id_responsable, nombre, descripcion, fecha_vencimiento, responsable, estado) 
            VALUES (:id_responsable, :nombre, :descripcion, :fecha_vencimiento, :responsable_nombre, 'pendiente') 
            RETURNING id, id_responsable, nombre, descripcion, fecha_vencimiento;
        """)
        
        try:
            result = await self.db.execute(query, {
                "id_responsable": tarea_data.id_responsable, 
                "nombre": tarea_data.name, 
                "descripcion": tarea_data.description, 
                "fecha_vencimiento": tarea_data.fecha_vencimiento,
                "responsable_nombre": nombre_responsable, 
            })
            await self.db.commit()
            return dict(result.mappings().first())
        except IntegrityError as e:
            await self.db.rollback()
            logger.error(f"Error de integridad: {type(e).__name__} - {str(e)}")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Error de integridad de datos.")
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Error detallado: {type(e).__name__} - {str(e)}")
            raise HTTPException(status_code=500, detail=str(e))