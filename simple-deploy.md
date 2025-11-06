# Simple Cloud Deployment

## Option 1: PythonAnywhere (FREE - Recommended)

1. Go to **pythonanywhere.com** → Sign up (free)
2. Upload these files via Files tab:
   - `app-light.py` (rename to `app.py`)
   - `requirements-light.txt` 
   - `templates/` folder
   - `static/` folder
   - `.env` file

3. Open Bash console, run:
   ```bash
   pip3.10 install --user -r requirements-light.txt
   ```

4. Web tab → Add new web app → Flask → Python 3.10
5. Set source code: `/home/yourusername/VotingSystem`
6. Set WSGI file to point to your app.py

**Your site: `https://yourusername.pythonanywhere.com`**

## Option 2: Replit (FREE)

1. Go to **replit.com** → Import from GitHub
2. Select your repository
3. Run automatically

## Option 3: Glitch (FREE)

1. Go to **glitch.com** → Import from GitHub  
2. Auto-deploys and provides public URL

## Features Available:
- ✅ Voter registration
- ✅ Email OTP login
- ✅ Voting system
- ✅ Admin panel (admin/ADMIN@123)
- ✅ Results display
- ✅ Public access for everyone