from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine
from app.routes import router

# Crear la aplicación FastAPI
app = FastAPI(title="Guest Feedback API")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)
    
# Incluir las rutas
app.include_router(router)
