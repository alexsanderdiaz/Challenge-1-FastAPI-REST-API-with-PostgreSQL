from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List

from app.database import get_session
from app.models import Feedback
from app.crud import create_feedback, get_feedback, get_stats
from app.schemas import FeedbackCreate, FeedbackResponse

# Se define la ruta para feedback 
router = APIRouter(prefix="/feedback", tags=["Feedback"])

@router.post("/", response_model=FeedbackResponse)
def create(data: FeedbackCreate, session: Session = Depends(get_session)):
    # Error 400:
    if not (1 <= data.rating <= 5):
        raise HTTPException(status_code=400, detail="Rating must be between 1 to 5")
    
    # Se convierte schema a modelo de DB
    feedback_db = Feedback.model_validate(data)
    return create_feedback(session, feedback_db)

@router.get("/", response_model=List[FeedbackResponse])
def list_all(
    limit: int = Query(default=10, le=100), 
    offset: int = 0, 
    session: Session = Depends(get_session)
):
    results = get_feedback(session, limit, offset)
    return results

@router.get("/stats")
def stats(session: Session = Depends(get_session)):
    avg, total = get_stats(session)
    
    # Error 404 
    # Si no hay feedback aún, podrías decidir si lanzar 404 o devolver ceros.
    if total == 0:
        raise HTTPException(status_code=404, detail="No feedback data found yet")
        
    return {
        "average_rating": round(avg, 2) if avg else 0, 
        "total_count": total
    }