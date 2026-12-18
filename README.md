# login-seguro

Aplicación web en Python (Flask) empaquetada con Docker y publicada automáticamente en GitHub Container Registry (GHCR) mediante GitHub Actions.

## Rutas

| Ruta | Descripción |
|------|-------------|
| `/` | Página de inicio |
| `/health` | Estado de la aplicación (`{"status": "ok"}`) |
| `/sumar/<a>/<b>` | Devuelve la suma de dos enteros |

## Ejecutar las pruebas

```bash
pip install -r requirements.txt
pytest -v
```

## Ejecutar con Docker

```bash
docker build -t login-seguro .
docker run --rm -p 8000:8000 login-seguro
```

Luego abrir http://localhost:8000.

## Publicación automática (GitHub Actions)

El archivo `.github/workflows/workflow.yml` se ejecuta en cada `push` a `main`:

1. **pruebas**: instala dependencias y ejecuta `pytest`.
2. **publicar-imagen**: solo si las pruebas pasan, construye la imagen y la publica en `ghcr.io/mpmnaranjo-lab/login-seguro` con las etiquetas `latest` y `sha-<commit>`.

### Hacer público el paquete

La primera vez, GHCR crea el paquete como privado. Para cambiarlo:

1. Entrar a **github.com/mpmnaranjo-lab?tab=packages** y abrir el paquete `login-seguro`.
2. Ir a **Package settings** → **Change visibility** → **Public**.

### Verificar la descarga

```bash
docker pull ghcr.io/mpmnaranjo-lab/login-seguro:latest
docker run --rm -p 8000:8000 ghcr.io/mpmnaranjo-lab/login-seguro:latest
```
