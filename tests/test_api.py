"""Pruebas mínimas de la API de ejemplo con SQLite local."""

import sys
from pathlib import Path

import pytest

REPOSITORIO = Path(__file__).resolve().parents[1]


@pytest.fixture
def cliente_api_basica(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ruta = str(REPOSITORIO / "src" / "api_basica")
    if ruta in sys.modules:
        pass
    # Evita reutilizar módulos de una ejecución previa.
    for nombre in list(sys.modules):
        if nombre in {
            "main",
            "database",
            "models",
            "schemas",
            "crud",
            "data",
        } or nombre.startswith("data."):
            del sys.modules[nombre]
    sys.path.insert(0, ruta)
    from fastapi.testclient import TestClient
    import main

    with TestClient(main.app) as cliente:
        yield cliente


def test_listado_inicial_vacio(cliente_api_basica):
    respuesta = cliente_api_basica.get("/api/")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_recurso_inexistente(cliente_api_basica):
    respuesta = cliente_api_basica.get("/api/1")
    assert respuesta.status_code == 404
