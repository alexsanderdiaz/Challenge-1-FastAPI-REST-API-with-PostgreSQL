from pydantic import BaseModel, Field
from datetime import datetime

#Clases pydantic para la validación de datos de Feedback
#Define el esquema para crear nuevo feedback
class FeedbackCreate(BaseModel):
    guest_name: str
    rating: int #= Field(ge=1, le=5)
    comment: str

#Define el esquema para la respuesta de feedback
class FeedbackResponse(BaseModel):
    id: int
    guest_name: str
    rating: int
    comment: str
    created_at: datetime
