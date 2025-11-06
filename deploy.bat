@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo Starting Voting System...
python app.py

pause