# Efat Anan Shekh Portfolio

Modern Flask portfolio website generated from the CV content in this repository.

## Local development

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/`.

## Vercel deployment

This repo is ready for Vercel's Python runtime:

- `app.py` exposes a top-level Flask `app`
- `requirements.txt` includes Flask
- static assets live in `static/`
- templates live in `templates/`

Import the GitHub repository in Vercel and select the Python / Flask project when prompted.
