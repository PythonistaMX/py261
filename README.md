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

El contenedor de desarrollo incluye un emisor OIDC local (`mock-oauth2-server`, servicio `oidc`) en el puerto 8080, junto a la aplicación en el 8000. OIDC es un servicio de identidad: le dice a la aplicación quién es el alumno.

Ese servicio tiene dos direcciones, definidas en `.env` a partir de `.env.example`:

- `OIDC_ISSUER` (`http://oidc:8080/default`) es la dirección interna. La aplicación la usa, desde su contenedor, para el *discovery*, el intercambio del código por un token y la descarga de claves (JWKS).
- `OIDC_PUBLIC_ISSUER` (`http://localhost:8080/default`) es la dirección pública: la que abre el navegador del alumno y la que debe aparecer en el token (campo `iss`). La aplicación valida el `iss` contra este valor.
- También se definen `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET` y `JWT_SECRET_KEY`.

Cuando la aplicación llame a `OIDC_ISSUER`, debe enviar la cabecera HTTP `Host` con el host y el puerto de `OIDC_PUBLIC_ISSUER` (en este entorno, `localhost:8080`), sin el esquema ni la ruta. En Python, con *httpx*:

```python
headers = {"Host": "localhost:8080"}  # host y puerto de OIDC_PUBLIC_ISSUER
httpx.get(f"{OIDC_ISSUER}/.well-known/openid-configuration", headers=headers)
httpx.post(f"{OIDC_ISSUER}/token", headers=headers, data=...)
httpx.get(f"{OIDC_ISSUER}/jwks", headers=headers)
```

El mock construye el `iss` a partir de esa cabecera `Host`. No uses `X-Forwarded-Host`: este servidor no la tiene en cuenta.

La integración continua no levanta ese contenedor: las pruebas simulan el proveedor de identidad. Hay una demo opcional con GitHub; el alumno usa sus propias credenciales en el `.env` local, que no se versiona.

El archivo `src/proyecto-base/app.yaml` es una muestra de despliegue en App Engine. El entorno de las prácticas es el contenedor de desarrollo.
