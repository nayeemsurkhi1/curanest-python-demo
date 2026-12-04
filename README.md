# CuraNest Python Demo

A Python-first wellness website demo built with NiceGUI, Django and FastAPI.

## Run locally

Python 3.11+:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python demo_app.py
```

Open http://localhost:8080.

The NiceGUI user interface is authored in Python. Django stores consultation enquiries in SQLite and provides the admin/API foundation. FastAPI is a separate optional FAQ service.

## Docker

```bash
docker build -t curanest-python-demo .
docker run --rm -p 8080:8080 -v curanest-data:/data curanest-python-demo
```

## Important

This is a demonstration, not a production healthcare platform. Do not enter real patient records or sensitive health data. Before public production use, add authentication, HTTPS, managed database, secret management, backups, retention controls, tests and monitoring. The AI FAQ must not diagnose or recommend treatment.

GitHub Pages cannot run Python. To publish the live interactive application, deploy this container to Azure Container Apps or another Python-capable host.
