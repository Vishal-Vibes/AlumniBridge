# Flask backend

PowerShell setup:
```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item ..\.env.example ..\.env
```
Create PostgreSQL database `alumnibridge`; edit root .env. From backend folder run `python run.py`. Health check: GET http://localhost:5000/api/v1/health.

For migrations, from backend folder with venv active:
```powershell
$env:FLASK_APP = "run:app"
flask db init
flask db migrate -m "initial schema"
flask db upgrade
```
Run db init only once; commit generated migrations for team use.
