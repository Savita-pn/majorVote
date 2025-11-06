from flask import Flask, request, jsonify, render_template, session, redirect
from flask_mail import Mail, Message
from flask_session import Session
from dotenv import load_dotenv
import os, sqlite3, base64, json, random, uuid
from datetime import datetime
from PIL import Image
from werkzeug.utils import secure_filename

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'voting_secret_key')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_DEFAULT_SENDER')

mail = Mail(app)
Session(app)

DATABASE = 'Election.db'
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS Student_details (
        Name TEXT, Email TEXT, Mobile TEXT, Username TEXT UNIQUE, Password TEXT, Photo TEXT, Age INTEGER)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Candidate (
        Name TEXT, PartyName TEXT, Photo TEXT, Age INTEGER, Description TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Vote (
        Name TEXT, Username TEXT, Email TEXT, Candidate TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Result (
        Name TEXT, Photo TEXT, PartyName TEXT, Votes INTEGER)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/admin')
def admin():
    if not session.get('admin'):
        return redirect('/')
    return render_template("Admin.html")

@app.route('/voter-login')
def voter_login():
    return render_template("student_login.html")

@app.route('/voter-registration')
def voter_registration():
    return render_template("student_registration.html")

@app.route('/register', methods=['POST'])
def register():
    try:
        full_name = request.form['fullName']
        age = int(request.form['age'])
        email = request.form['email']
        mobile = request.form['mobile']
        username = request.form['username']
        password = request.form['password']
        photo_data_url = request.form['photoData']

        if age < 18:
            return jsonify({"success": False, "message": "Minimum age requirement is 18 years."})

        header, encoded = photo_data_url.split(",", 1)
        image_data = base64.b64decode(encoded)
        photo_filename = f"{username}.png"
        photo_path = os.path.join(UPLOAD_FOLDER, photo_filename)
        with open(photo_path, "wb") as f:
            f.write(image_data)

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO Student_details (Name, Email, Mobile, Username, Password, Photo, Age) VALUES (?, ?, ?, ?, ?, ?, ?)',
                      (full_name, email, mobile, username, password, photo_path, age))
        conn.commit()
        conn.close()
        return jsonify({"success": True})
    except sqlite3.IntegrityError:
        return jsonify({"success": False, "message": "Username already exists."})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('SELECT Name, Email, Mobile, Username, Photo, Age FROM Student_details WHERE Email = ? AND Password = ?', (email, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            otp = str(random.randint(100000, 999999))
            session['otp'] = otp
            session['otp_user'] = email
            
            name = result[0]
            msg = Message(subject="Your OTP Code", recipients=[email])
            msg.body = f"Hello {name},\n\nYour OTP is: {otp}\nValid for 5 minutes."
            mail.send(msg)
            return jsonify({'success': True, 'message': f'OTP sent to {email}'})
        else:
            return jsonify({'success': False, 'message': 'Invalid email or password.'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    try:
        data = request.get_json()
        email = data.get('email')
        otp_input = data.get('otp')

        if session.get("otp") == otp_input and session.get("otp_user") == email:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()
            cursor.execute("SELECT Name, Email, Mobile, Username, Photo, Age FROM Student_details WHERE Email = ?", (email,))
            result = cursor.fetchone()
            conn.close()

            if result:
                session["user"] = {
                    "name": result[0], "email": result[1], "mobile": result[2],
                    "username": result[3], "photo": result[4], "age": result[5]
                }
                session.pop("otp", None)
                session.pop("otp_user", None)
                return jsonify({"success": True, "redirect": "/voter-details"})
        
        return jsonify({"success": False, "message": "Invalid OTP"})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/admin-login', methods=['POST'])
def admin_login():
    try:
        data = request.get_json() or request.form
        username = data.get('username')
        password = data.get('password')

        if username == 'admin' and password == 'ADMIN@123':
            session['admin'] = True
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials.'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/voter-details')
def voter_details():
    if 'user' not in session:
        return redirect('/voter-login')
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT Candidate FROM Vote WHERE Username = ?', (session['user']['username'],))
    vote_record = cursor.fetchone()
    conn.close()
    
    has_voted = vote_record is not None
    voted_candidate = vote_record[0] if vote_record else None
    voter_id = f"VID{str(uuid.uuid4())[:8].upper()}"
    
    return render_template('voter_details.html', user=session['user'], has_voted=has_voted, 
                         voted_candidate=voted_candidate, voter_id=voter_id)

@app.route('/voting-page')
def voting_page():
    if 'user' not in session:
        return redirect('/voter-login')
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Vote WHERE Username = ?', (session['user']['username'],))
    if cursor.fetchone():
        conn.close()
        return redirect('/voter-details')
    
    cursor.execute('SELECT Name, PartyName, Photo, Age, Description FROM Candidate')
    candidates = cursor.fetchall()
    conn.close()
    
    return render_template('candidates.html', candidates=candidates, user=session['user'])

@app.route('/submit-vote', methods=['POST'])
def submit_vote():
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Authentication required'})
    
    try:
        data = request.get_json()
        candidate = data.get('candidate')
        user = session['user']
        
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Vote WHERE Username = ?', (user['username'],))
        if cursor.fetchone():
            conn.close()
            return jsonify({'success': False, 'message': 'You have already voted'})
        
        cursor.execute('INSERT INTO Vote (Name, Username, Email, Candidate) VALUES (?, ?, ?, ?)',
                      (user['name'], user['username'], user['email'], candidate))
        
        cursor.execute('SELECT * FROM Result WHERE Name = ?', (candidate,))
        if cursor.fetchone():
            cursor.execute('UPDATE Result SET Votes = Votes + 1 WHERE Name = ?', (candidate,))
        else:
            cursor.execute('SELECT PartyName, Photo FROM Candidate WHERE Name = ?', (candidate,))
            candidate_info = cursor.fetchone()
            if candidate_info:
                cursor.execute('INSERT INTO Result (Name, Photo, PartyName, Votes) VALUES (?, ?, ?, 1)',
                              (candidate, candidate_info[1], candidate_info[0]))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Vote recorded successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/results')
def results():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT Name, Photo, PartyName, Votes FROM Result ORDER BY Votes DESC')
    results = cursor.fetchall()
    conn.close()
    return render_template('result.html', results=results)

@app.route('/add-candidate', methods=['POST'])
def add_candidate():
    if not session.get('admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        name = request.form['name']
        party_name = request.form['partyName']
        age = int(request.form['age'])
        description = request.form['description']
        photo = request.files['photo']
        
        if photo:
            filename = secure_filename(photo.filename)
            photo_path = os.path.join(UPLOAD_FOLDER, 'candidates', filename)
            os.makedirs(os.path.dirname(photo_path), exist_ok=True)
            photo.save(photo_path)
            photo_url = f'static/uploads/candidates/{filename}'
        else:
            return jsonify({'success': False, 'message': 'Photo required'})
        
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO Candidate (Name, PartyName, Photo, Age, Description) VALUES (?, ?, ?, ?, ?)',
                      (name, party_name, photo_url, age, description))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return '', 204

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)