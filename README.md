# Vaccine Website Backend

This is the Flask backend version of the original static HTML site.

## Run it

```powershell
pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Structure

- `app.py` contains the Flask routes.
- `templates/` contains the migrated HTML pages.
- `static/` contains CSS, images, videos, and downloadable originals.

## Deploy to Render

1. Put this `vaccine_backend` folder in a GitHub repository.
2. In Render, create a new Web Service from that repository.
3. Use these settings:

```text
Language: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

The app reads Render's `PORT` environment variable automatically and binds to
`0.0.0.0`, so it can receive public web traffic.
