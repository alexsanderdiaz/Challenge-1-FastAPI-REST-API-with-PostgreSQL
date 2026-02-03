from sqlmodel import Session, select, func
from app.models import Feedback

# Logica CRUD para Feedback
def create_feedback(session: Session, feedback: Feedback):
    session.add(feedback)
    session.commit()
    session.refresh(feedback)
    return feedback

def get_feedback(session: Session, limit: int, offset: int):
    return session.exec(
        select(Feedback).offset(offset).limit(limit)
    ).all()

def get_stats(session: Session):
    return session.exec(
        select(func.avg(Feedback.rating),
        func.count(Feedback.id))
    ).one()
