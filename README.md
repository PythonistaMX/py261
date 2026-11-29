# py261

Apuntes del curso APIs asíncronas con SQLAlchemy y FastAPI.

## Entorno de trabajo

El curso se practica en un [contenedor de desarrollo](https://containers.dev/) (`.devcontainer/`) o en GitHub Codespaces, con Python 3.15 y las dependencias fijadas en `requirements.txt`. La integración continua ejecuta pytest en Python 3.13, 3.14 y 3.15.

Para trabajo local sin contenedor:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Las credenciales (por ejemplo, de Cloud SQL) no se versionan. Copia `.env.example` a `.env` para el trabajo local, o defínelas en Secret Manager al desplegar.

El archivo `src/proyecto-base/app.yaml` es una muestra de despliegue en App Engine. El entorno de las prácticas es el contenedor de desarrollo.
