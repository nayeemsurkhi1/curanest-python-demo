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

Run `python manage.py runserver 8000` in a second terminal, then open http://127.0.0.1:8000/admin/. The NiceGUI website runs separately on port 8080.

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

## Deploy publicly on Render

A Render Blueprint is included in `render.yaml`.

1. Sign in to [Render](https://dashboard.render.com/).
2. Connect your GitHub account and authorize access to `nayeemsurkhi1/curanest-python-demo`.
3. In Render, choose **New → Blueprint**.
4. Select this repository and the `main` branch.
5. Review the service named `curanest-python-demo`, then click **Apply**.
6. Wait for the Docker build and deploy to finish. Render will show the public `https://curanest-python-demo.onrender.com` URL (or a generated service URL if that name is unavailable).

The included Blueprint uses Render's free web-service plan for a demo. Free services sleep after 15 minutes without traffic and can take about a minute to wake. Their filesystem is ephemeral, so SQLite demo enquiries can be lost on restart, redeploy or sleep. Do not use this configuration for real client/patient data or production. For persistent data, connect a durable managed database and use an appropriate paid production setup.

GitHub Pages cannot execute Python. If you want to keep the GitHub Pages `/demo` address, it can link or redirect to the Render URL, but the Python process itself must run on Render.

## Demo safety

This is a starter demo, not a production healthcare platform. Do not enter real patient records or sensitive health information. Before public production use, configure HTTPS, authentication, authorization, secret management, a managed database, backups, retention/consent controls, automated tests and monitoring. The FAQ assistant must not diagnose, interpret medical records or recommend treatment.

The interface is written in Python. Web browsers still render web interfaces using browser technologies internally; NiceGUI removes the need to hand-author a separate HTML/CSS/JavaScript frontend.
