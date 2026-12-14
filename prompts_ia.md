# Bitácora de Prompts IA - Hito 4 (Fudo REST)

## 1. Configuración de DRF, CORS y Multimedia
* **Rol:** Ingeniero Back-End especialista en Django y Django REST Framework.
* **Tarea:** Configurar `settings.py` y `urls.py` con `CorsMiddleware` en primer orden, `CORS_ALLOWED_ORIGINS` para `http://localhost:5173`, `JWTAuthentication` y despacho de archivos multimedia (`MEDIA_URL` y `MEDIA_ROOT`).
* **Contexto:** Proyecto Fudo REST con arquitectura desacoplada entre Front-End en Vite (puerto 5173) y Back-End en Django (127.0.0.1:8000).
* **Formato:** Código Python limpio y explicación paso a paso.

## 2. Modelos, Serializadores, Validaciones y Seguridad JWT
* **Rol:** Desarrollador Back-End Python/DRF.
* **Tarea:** Implementar `InfoRestaurante`, `CategoriaMenu` y `Plato`, junto a sus `ModelSerializer` (`categoria_nombre`, validación de precio > 0 y bloqueo de códigos terminados en `-TST`), `ViewSet` con `IsAuthenticatedOrReadOnly` y rutas `/api/token/` y `/api/token/refresh/`.
* **Contexto:** Contrato oficial de endpoints para lectura pública y mutaciones protegidas con `Authorization: Bearer <token>`.
* **Formato:** Archivos estructurados listos para integrar en `menu/` y `fudo_api/`.