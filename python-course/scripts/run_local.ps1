# Runner for PowerShell to create venv and run Flask webapp
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -U pip
pip install -r requirements.txt
cd webapp
python app.py
