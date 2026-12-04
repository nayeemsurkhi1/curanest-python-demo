# CuraNest Python Demo

A Python-first wellness website demo. The UI is authored in Python with NiceGUI; Django stores consultation enquiries and provides admin; FastAPI exposes a separate general-information FAQ endpoint.

## Run locally (Windows)

```powershell
py -3.11 -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python demo_app.py
```

Open http://127.0.0.1:8080.

## Run locally (macOS/Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python demo_app.py
```

## Django admin

Create an admin user:

```bash
python manage.py createsuperuser
```

Open http://127.0.0.1:8080/admin/ after starting the app. The admin route is served by Django's admin application through the same ASGI/WSGI configuration; if you need an independent admin server, run `python manage.py runserver 8000` in another terminal.

## FastAPI FAQ service

In a second terminal:

```bash
uvicorn ai_service.main:app --app-dir . --host 0.0.0.0 --port 8001
```

Open http://127.0.0.1:8001/docs. Health endpoint: `/health`. FAQ endpoint: `POST /assistant/ask`.

## Docker

```bash
docker build -t curanest-python-demo .
docker run --rm -p 8080:8080 -v curanest-data:/data curanest-python-demo
```

## Public hosting

GitHub Pages cannot execute Python. To publish this live NiceGUI/Django application, deploy the Docker container to a Python-capable service such as Azure Container Apps, then share that service URL. A GitHub Pages path can link to the deployed service, but cannot itself host the Python process.

## Demo safety

This is a starter demo, not a production healthcare platform. Do not enter real patient records or sensitive health information. Before public production use, configure HTTPS, authentication, authorization, secret management, a managed database, backups, retention/consent controls, automated tests and monitoring. The FAQ assistant must not diagnose, interpret medical records or recommend treatment.

The interface is written in Python. Web browsers still render web interfaces using browser technologies internally; NiceGUI removes the need to hand-author a separate HTML/CSS/JavaScript frontend.
