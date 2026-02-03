import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.main import app
from app.database import get_session

# 1. Configuración de Base de Datos para Tests (SQLite en memoria)
sqlite_url = "sqlite:///./test.db"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

# Función para que los tests usen esta DB y no la de producción
def override_get_session():
    with Session(engine) as session:
        yield session

app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    SQLModel.metadata.create_all(engine)
    yield
    SQLModel.metadata.drop_all(engine)

# --- LOS 3 TESTS ---

# Test 1: Crear Feedback Exitosamente (POST)
def test_create_feedback_success():
    response = client.post("/feedback/", json={
        "guest_name": "Juan Perez",
        "rating": 5,
        "comment": "Excelente servicio"
    })
    assert response.status_code == 201 # O 200 según tu código
    data = response.json()
    assert data["guest_name"] == "Juan Perez"
    assert data["rating"] == 5

# Test 2: Error por Rating Inválido (POST - Error 400)
def test_create_feedback_invalid_rating():
    # Enviamos un rating de 10 (el máximo es 5)
    response = client.post("/feedback/", json={
        "guest_name": "Inquilino Error",
        "rating": 10,
        "comment": "Mal rating"
    })
    # Aquí verificamos que devuelva el 400 que pide el challenge
    assert response.status_code == 400
    assert response.json()["detail"] == "Rating must be between 1 and 5"

# Test 3: Obtener Estadísticas (GET /stats)
def test_get_stats():
    # Primero insertamos un dato para tener qué calcular
    client.post("/feedback/", json={"guest_name": "A", "rating": 5, "comment": "Ok"})
    client.post("/feedback/", json={"guest_name": "B", "rating": 3, "comment": "Ok"})
    
    response = client.get("/feedback/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["total_count"] == 2
    assert data["average_rating"] == 4.0 # (5+3)/2