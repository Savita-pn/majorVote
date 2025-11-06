# Cloud Deployment Guide

## 1. Railway (Recommended)
- Visit: railway.app
- Connect GitHub repo
- Auto-deploys with railway.json
- Public URL provided instantly

## 2. Render
- Visit: render.com  
- Connect GitHub repo
- Uses render.yaml config
- Free tier available

## 3. Heroku
```bash
heroku create your-voting-app
git push heroku main
```

## 4. PythonAnywhere
- Upload files via web interface
- Configure WSGI file
- Free tier: yourusername.pythonanywhere.com

## Access URLs:
- Main Site: https://your-app.domain.com
- Admin Panel: https://your-app.domain.com/admin
- Login: admin / ADMIN@123