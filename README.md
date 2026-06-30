# Drop Web (Django)

Minimal Django site with three pages:

- `/` landing page
- `/privacy/` privacy page
- `/terms/` terms page

## Run locally

```bash
cd web
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

Then open <http://127.0.0.1:8000/>.
