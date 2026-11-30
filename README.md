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

El contenedor de desarrollo incluye un emisor OIDC local (`mock-oauth2-server`, servicio `oidc`) en el puerto 8080, junto a la aplicación en el 8000. Desde el contenedor de la app el issuer es `http://oidc:8080/default`; desde el navegador, `http://localhost:8080/default`. Las variables `OIDC_ISSUER`, `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET` y `JWT_SECRET_KEY` se definen en `.env` a partir de `.env.example`.

La integración continua no levanta ese contenedor: las pruebas simulan el proveedor de identidad. Hay una demo opcional con GitHub; el alumno usa sus propias credenciales en el `.env` local, que no se versiona.

El archivo `src/proyecto-base/app.yaml` es una muestra de despliegue en App Engine. El entorno de las prácticas es el contenedor de desarrollo.
