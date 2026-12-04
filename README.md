# CuraNest Python Website Demo

A Python-first recreation of the public CuraNest Holistic Health Hub website, using NiceGUI for the browser UI and Django for enquiry storage/admin.

- **Reference website:** https://curanestwellness.com/
- **Source repository:** https://github.com/nayeemsurkhi1/curanest-python-demo
- **UI entry point:** `demo_app.py`
- **Backend:** Django + SQLite for demo enquiries; a FastAPI route accepts the enquiry form.

## What is implemented

The Python-authored page includes the reference site's main information architecture: announcement bar, sticky navigation, hero, enquiry form, founder/about section, ₹499 consultation section, all 12 service cards, conditions grid, trust/benefits section, result highlights, seven client-story cards, videos, FAQ, eight blog-topic cards, contact details, footer and WhatsApp action.

The UI styling is authored in the Python entry point and rendered by NiceGUI in the browser. This is not a pixel-certified copy: exact visual parity still requires a browser screenshot comparison at desktop and mobile widths and adjustment against the live reference. Existing CuraNest image assets are referenced from the live site.

The reference site includes health outcome and testimonial claims. The demo labels outcomes as website-reported and advises verification; do not treat these as independently validated medical evidence or use them as guarantees.

## Run locally (Windows)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python demo_app.py
```

Open http://127.0.0.1:8080.

## Django admin

```powershell
python manage.py createsuperuser
python manage.py runserver 8000
```

Open http://127.0.0.1:8000/admin/ in a second terminal while the NiceGUI site runs on port 8080.

## Deploy publicly on Render

A Render Blueprint is included in `render.yaml`.

1. Sign in to https://dashboard.render.com/.
2. Connect GitHub and authorize access to `nayeemsurkhi1/curanest-python-demo`.
3. Choose **New → Blueprint**.
4. Select this repository and the `main` branch.
5. Review the `curanest-python-demo` web service and select **Apply**.
6. Wait for the Docker build and deploy. Render will display the actual public URL.

**Deployment is not yet confirmed.** The expected `https://curanest-python-demo.onrender.com` address has not been verified and must not be treated as live until Render creates the service and reports a successful deploy.

The Blueprint targets Render's free web-service plan. Free services sleep after inactivity and their filesystem is ephemeral. SQLite demo enquiries can be lost after a restart or redeploy. Do not store real patient information. For persistent use, configure a managed database, backups, authentication, authorization, secret management, retention/consent controls, monitoring and an appropriate production hosting plan.

GitHub Pages cannot run Python. The Python app needs a Python-capable host such as Render.

## Automated checks

GitHub Actions workflow `.github/workflows/ci.yml` installs dependencies, compiles Python files, runs `manage.py check` and applies migrations on pushes and pull requests to `main`.

## Safety and privacy

This is a demo, not a production healthcare platform. Do not enter real patient records, medical documents, or sensitive health information. The website content is general information and is not a substitute for diagnosis or treatment by a qualified medical professional. Do not stop or change prescribed treatment based on this demo.

