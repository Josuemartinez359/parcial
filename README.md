# Despliegue en Render (resumen rápido)

Este repositorio contiene una aplicación Django en la carpeta `actividad 1`.

Pasos mínimos para desplegar en Render:

1. En Render, crea un nuevo Web Service. Si tu aplicación Django está dentro de `actividad 1`, pon `Root Directory` = `actividad 1`.

2. Variables de entorno (en Render):
   - SECRET_KEY — string seguro
   - DEBUG = False
   - DATABASE_URL — URL completa de la base de datos Postgres
   - ALLOWED_HOSTS — ejemplo: `my-app.onrender.com,localhost`

    Nota: si no configuras `ALLOWED_HOSTS` en Render, the app will automatically add Render's hostname (RENDER_EXTERNAL_HOSTNAME) to the Django ALLOWED_HOSTS at runtime. Still recommended to set ALLOWED_HOSTS explicitly for production security.

3. Build & Start (Render detecta Python):
   - Build command: `pip install -r requirements.txt && bash ./scripts/render_deploy.sh`
    - Start command: Render usará `Procfile` para lanzar: `web: gunicorn mysite.wsgi:application` (si `Root Directory` = `actividad 1`).

Nota sobre el hook automático de deploy:

   - He añadido `scripts/render_deploy.sh` que ejecuta `manage.py migrate` y `manage.py collectstatic`.
   - El Build command en render.yaml debe incluir `bash ./scripts/render_deploy.sh` para garantizar que `staticfiles/` se genere.
   - En Render configura el Build Command a:
      `pip install -r requirements.txt && bash ./scripts/render_deploy.sh`

4. Asegúrate de que `requirements.txt` contiene: gunicorn, whitenoise, dj-database-url, psycopg2-binary (ya añadido).

5. Si no quieres usar `Root Directory`, añade un Procfile en la raíz del repo que haga `cd "actividad 1" && gunicorn mysite.wsgi:application`.

6. Recomendaciones de seguridad: activar HTTPS, setear cookies seguras, y no mantener `DEBUG=True` en producción.
