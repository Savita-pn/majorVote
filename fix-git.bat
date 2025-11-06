@echo off
echo Fixing Git repository...

git rm -r --cached .venv/
git rm -r --cached flask_session/
git rm -r --cached static/uploads/
git rm -r --cached static/protocard/
git rm --cached Election.db

git add .gitignore
git commit -m "Fix: Remove large files and add proper .gitignore"
git push origin main

echo Done! Repository cleaned.