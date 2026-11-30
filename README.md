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
- `OIDC_CLIENT_ID` (`py261-clase`) es el identificador público de la aplicación ante el emisor. No es una contraseña.
- `OIDC_CLIENT_SECRET` es opcional: el emisor local no lo exige. No pongas un secreto real en `.env.example`.
- `OIDC_REDIRECT_URI` (`http://localhost:8000/callback`) es la dirección a la que el emisor devuelve el código de autorización.
- También se define `JWT_SECRET_KEY`.

Cuando la aplicación llame a `OIDC_ISSUER`, debe enviar la cabecera HTTP `Host` con el host y el puerto de `OIDC_PUBLIC_ISSUER` (en este entorno, `localhost:8080`), sin el esquema ni la ruta. En Python, con *httpx*:

```python
headers = {"Host": "localhost:8080"}  # host y puerto de OIDC_PUBLIC_ISSUER
httpx.get(f"{OIDC_ISSUER}/.well-known/openid-configuration", headers=headers)
httpx.post(f"{OIDC_ISSUER}/token", headers=headers, data=...)
httpx.get(f"{OIDC_ISSUER}/jwks", headers=headers)
```

El mock construye el `iss` a partir de esa cabecera `Host`. No uses `X-Forwarded-Host`: este servidor no la tiene en cuenta.

### Cómo está configurado el emisor de clase

La configuración está en `.devcontainer/mock-oauth2-config.json`. El formato JSON no admite comentarios, así que cada clave se explica aquí:

- `interactiveLogin: false`: no aparece un formulario de inicio de sesión. Al pedir la autorización, el emisor redirige de inmediato a `OIDC_REDIRECT_URI` con el código. Así las celdas corren sin abrir un navegador.
- `tokenCallbacks`: reglas que deciden qué datos (*claims*) lleva cada token.
  - `issuerId: "default"`: la regla aplica al emisor `/default`, el de `OIDC_ISSUER`.
  - `tokenExpiry: 900`: los tokens duran 900 segundos (15 minutos), igual que `JWT_DURACION_SEGUNDOS`. El token trae `exp - iat = 900` y la respuesta, `expires_in: 900`.
  - `requestMappings`: la regla se activa cuando el parámetro `client_id`, enviado en el cuerpo de la petición de token, vale `py261-clase` (el valor de `OIDC_CLIENT_ID`).
  - `claims.sub: "alumno-py261"`: el usuario de práctica. Como no hay formulario, todos los tokens de clase identifican a esta misma persona.
  - `claims.aud: ["py261-clase"]`: la audiencia del token es el identificador del cliente, así que la aplicación valida `aud` contra `OIDC_CLIENT_ID`.

Si cambias `OIDC_CLIENT_ID` en tu `.env`, cambia también `match` y `aud` en ese archivo; si no, el token no tendrá el `sub` ni el `aud` esperados.

Rutas del emisor, tal como las publica el descubrimiento (con `Host: localhost:8080`):

- Descubrimiento: `http://localhost:8080/default/.well-known/openid-configuration`
- Autorización: `http://localhost:8080/default/authorize`
- Token: `http://localhost:8080/default/token`
- Claves (JWKS): `http://localhost:8080/default/jwks`. La clave de firma tiene `kid` `default` y algoritmo RS256.

Dentro del contenedor de la aplicación, esas rutas se piden por `OIDC_ISSUER` (`http://oidc:8080/...`) con la cabecera `Host: localhost:8080`.

La integración continua no levanta ese contenedor: las pruebas simulan el proveedor de identidad. Hay una demo opcional con GitHub; el alumno usa sus propias credenciales en el `.env` local, que no se versiona.

El archivo `src/proyecto-base/app.yaml` es una muestra de despliegue en App Engine. El entorno de las prácticas es el contenedor de desarrollo.
