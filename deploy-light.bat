@echo off
echo ========================================
echo    Lightweight Cloud Deploy
echo ========================================

echo Copying light version...
copy app-light.py app.py
copy requirements-light.txt requirements.txt
copy Dockerfile-light Dockerfile

echo.
echo Choose deployment:
echo 1. Railway: railway up
echo 2. Render: Push to GitHub
echo 3. Heroku: git push heroku main
echo.

echo Your voting system will be live with:
echo - Voter registration/login
echo - OTP verification  
echo - Secure voting
echo - Admin panel
echo - Real-time results
echo.
pause