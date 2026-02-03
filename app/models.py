#Modelo para gestionar los comentarios y valoraciones
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

#Modelo de Feedback de los huéspedes
# representa la tabla de feedback en la base de datos
class Feedback(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    guest_name: str
    rating: int = Field(ge=1, le=5)
    comment: str
    created_at: datetime = Field(default_factory=datetime.utcnow)