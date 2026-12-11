# DocuMind AI - Day 1 setup script (run from the project folder in PowerShell)
# Usage:  .\setup.ps1
python --version
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip freeze > requirements.lock.txt
python check_setup.py
Write-Host "`nDone. Lock file saved as requirements.lock.txt (working versions on your machine)."
