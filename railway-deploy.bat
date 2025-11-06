@echo off
echo ========================================
echo    Railway Cloud Deploy
echo ========================================

echo Installing Railway CLI...
npm install -g @railway/cli

echo.
echo Login to Railway...
railway login

echo.
echo Deploying to Railway...
railway up

echo.
echo Your app will be live at: https://your-app.railway.app
pause