@echo off
echo ========================================
echo    VotingSystem Docker Deploy
echo ========================================

echo Building Docker image...
docker build -t voting-system .

echo.
echo Starting containers...
docker-compose up -d

echo.
echo Application deployed!
echo Access at: http://localhost:5000
echo.
echo To stop: docker-compose down
pause