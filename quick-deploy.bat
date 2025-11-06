@echo off
echo ========================================
echo    VotingSystem Quick Deploy
echo ========================================

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Starting the application...
echo Access at: http://localhost:5000
echo Admin Panel: http://localhost:5000/admin
echo.

python app.py
pause