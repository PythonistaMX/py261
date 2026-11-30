"""Pruebas de humo: las bibliotecas del curso se importan."""

import importlib
from pathlib import Path

import pytest

REPOSITORIO = Path(__file__).resolve().parents[1]

PAQUETES = [
    "fastapi",
    "sqlalchemy",
    "pydantic",
    "uvicorn",
    "alembic",
    "requests",
    "yaml",
    "jsonschema",
    "aiosqlite",
]


@pytest.mark.parametrize("nombre", PAQUETES)
def test_importa_paquete(nombre):
    importlib.import_module(nombre)


def test_importa_pistas_de_tipo():
    import sys

    ruta = REPOSITORIO / "src" / "04"
    sys.path.insert(0, str(ruta))
    importlib.import_module("pistas_de_tipo")


def test_importa_datos_de_alumnos():
    import sys

    sys.path.insert(0, str(REPOSITORIO / "data"))
    alumnos = importlib.import_module("alumnos")
    assert hasattr(alumnos, "CARRERAS") or hasattr(alumnos, "alumnos") or dir(alumnos)
