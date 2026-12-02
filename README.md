# Taller 3: Docker y GitHub Actions

**Estudiante:** Ralay Montaño Hurtado  
**Código estudiantil:** 2460997  
**Repositorio:** https://github.com/raly-cpu/docker-challenge-plantilla

Aplicación de tareas en Flask con PostgreSQL. La solución incluye Docker Compose, integración continua con GitHub Actions, publicación de la imagen a GHCR y despliegue público en Render.

## Aplicación publicada

**URL pública:** https://taller3-docker-app-rm4k.onrender.com

La ruta `/health` comprueba que la aplicación y PostgreSQL estén conectados. La página principal permite crear y consultar tareas.

## Docker local

Requisitos: Docker y Docker Compose.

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

La URL de conexión usa el hostname `db` porque Compose crea una red interna y registra los servicios por nombre. Dentro del contenedor `web`, `localhost` apunta al contenedor Flask, no al contenedor PostgreSQL.

El `Dockerfile` define la imagen de Flask y Docker Compose ejecuta la aplicación junto con PostgreSQL. El estado de la base queda en el volumen, separado de los contenedores.

## GitHub Actions y GHCR

El workflow `.github/workflows/ci-cd.yml` corre flake8 y pytest en pushes y pull requests. En pushes a `main`, si lint y pruebas pasan, construye la imagen para `linux/amd64` y la publica en:

```text
ghcr.io/raly-cpu/docker-challenge-plantilla:main
```

La publicación usa el token temporal `GITHUB_TOKEN` con el permiso mínimo `packages: write`. El job de Render puede llamar un Deploy Hook si se configura el secreto `RENDER_DEPLOY_HOOK`.

## Despliegue en Render

El archivo `render.yaml` configura el servicio web Docker y su variable `DATABASE_URL`, conectada a PostgreSQL. Render construye desde el Dockerfile del repositorio y despliega cambios de `main).

Los recursos se crearon en el plan gratuito de Render. La base PostgreSQL gratuita vence a los 30 días y el servicio web gratuito puede suspenderse por inactividad.

## Evidencia

El workflow `.github/workflows/docker-challenge.yml` valida la configuración, construye y levanta ambos contenedores, prueba la API y comprueba persistencia después de `docker compose down` y otro `up`. Los resultados están en la pestaña Actions del repositorio.
