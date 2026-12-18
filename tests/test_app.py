import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_inicio_responde_200(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "Aplicación web en Python" in respuesta.get_data(as_text=True)


def test_health_devuelve_ok(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"status": "ok"}


def test_sumar_con_numeros_positivos(client):
    respuesta = client.get("/sumar/2/3")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"resultado": 5}


def test_sumar_con_cero(client):
    respuesta = client.get("/sumar/0/7")
    assert respuesta.get_json() == {"resultado": 7}


def test_ruta_inexistente_devuelve_404(client):
    respuesta = client.get("/no-existe")
    assert respuesta.status_code == 404
