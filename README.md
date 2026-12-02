# Taller 3: Docker y GitHub Actions

**Estudiante:** Ralay Montaño Hurtado  
**Código estudiantil:** 2460997  
**Repositorio:** https://github.com/raly-cpu/docker-challenge-plantilla

Aplicación Flask de tareas con PostgreSQL, contenida con Docker Compose. El workflow de GitHub Actions ejecuta lint y pruebas, publica una imagen en GHCR desde `main` y puede disparar el despliegue en Render.

## Mi solución: Docker

Requisitos: Docker y el plugin Docker Compose.

Desde la raíz del repositorio:

```bash
docker compose config
docker compose up --build -d
docker compose ps
curl http://localhost:5000/health
curl -X POST http://localhost:5000/tasks -H "Content-Type: application/json" -d '{"title":"Mi primera tarea"}'
curl http://localhost:5000/tasks
```

Para comprobar la persistencia, ejecuta `docker compose down`, vuelve a iniciar con `docker compose up -d` y consulta `/tasks`. El volumen nombrado `postgres_data` conserva la base al bajar los contenedores. `docker compose down -v` también borra el volumen y sus datos.

La URL de conexión usa el hostname `db` porque Compose crea una red interna y registra los servicios por nombre. Dentro del contenedor `web`, `localhost` apunta al propio contenedor Flask, no al contenedor PostgreSQL.

El `Dockerfile` define cómo construir la imagen de Flask; Docker Compose construye y ejecuta esa imagen junto con PostgreSQL. El estado de PostgreSQL queda en el volumen, separado de los contenedores.

## Integración continua y publicación

El workflow `.github/workflows/ci-cd.yml` corre flake8 y pytest en pushes y pull requests. En un push a `main`, si ambos pasan, construye la imagen para `linux/amd64` y la publica en:

```text
ghcr.io/raly-cpu/docker-challenge-plantilla:main
```

La publicación usa el token temporal `GITHUB_TOKEN` y el permiso mínimo `packages: write`. Si el paquete queda privado, Render necesita una credencial GHCR con permiso `read:packages`; también se puede hacer público desde GitHub Packages para descargarlo sin credenciales.

## Despliegue en Render

1. Crea una base PostgreSQL y un Web Service de tipo **Existing Image** con la imagen de GHCR.
2. Configura `DATABASE_URL` usando la URL interna de la base de Render.
3. Si GHCR mantiene la imagen privada, agrega en Render una credencial de GHCR con permiso de lectura.
4. Guarda el Deploy Hook del servicio como Actions secret `RENDER_DEPLOY_HOOK`. El workflow lo llama después de publicar una imagen desde `main`.

**URL pública del servicio Render:** pendiente de crear el servicio y completar el despliegue.

Las instancias gratuitas de PostgreSQL de Render vencen a los 30 días; los servicios web gratuitos pueden suspenderse por inactividad.

## Evidencia de ejecución

El workflow `.github/workflows/docker-challenge.yml` valida la configuración, construye y levanta ambos contenedores, prueba la API y comprueba que los datos persistan tras `docker compose down` y otro `up`. Revisa el resultado del workflow **Docker Challenge - Evaluacion automatica** en la pestaña Actions después de integrar esta rama.
