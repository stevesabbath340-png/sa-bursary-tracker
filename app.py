from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "super-secret-key-change-in-production"   # Change this later

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# Simple User class
class User(UserMixin):
    def __init__(self, id, username):
        self.id = id
        self.username = username

@login_manager.user_loader
def load_user(user_id):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT id, username FROM users WHERE id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return User(row[0], row[1])
    return None

# Create database if not exists
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)''')
    conn.commit()
    conn.close()

init_db()

# In-memory saved bursaries per user (for simplicity - can improve later)
user_saved = {}   # {user_id: [bursary_dicts]}

all_bursaries = [
    {"name": "SITA Bursary", "field": "IT", "deadline": "1 April 2026", "link": "https://www.sita.co.za/careers/bursaries"},
    {"name": "City of Ekurhuleni", "field": "Engineering", "deadline": "3 April 2026", "link": "https://www.ekurhuleni.gov.za/bursaries"},
    {"name": "ESKOM Bursary", "field": "Engineering", "deadline": "15 April 2026", "link": "https://www.eskom.co.za/bursaries"},
    {"name": "SASOL Engineering Bursary", "field": "Engineering", "deadline": "30 April 2026", "link": "https://www.sasol.com/careers/bursaries"},
    {"name": "Microsoft SA IT Bursary", "field": "IT", "deadline": "10 April 2026", "link": "https://www.microsoft.com/en-za/"},
]

@app.route('/')
@login_required
def home():
    selected_field = request.args.get('field', 'All')
    if selected_field != 'All':
        filtered = [b for b in all_bursaries if b['field'] == selected_field]
    else:
        filtered = all_bursaries

    saved_count = len(user_saved.get(current_user.id, []))
    return render_template('index.html', 
                           bursaries=filtered,
                           fields=['All', 'IT', 'Engineering'],
                           selected_field=selected_field,
                           saved_count=saved_count)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        row = c.fetchone()
        conn.close()

        if row and check_password_hash(row[1], password):
            user = User(row[0], username)
            login_user(user)
            return redirect(url_for('home'))
        else:
            flash("Invalid username or password")
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        hashed = generate_password_hash(password)
        try:
            conn = sqlite3.connect('users.db')
            c = conn.cursor()
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed))
            conn.commit()
            conn.close()
            flash("Registration successful! Please login.")
            return redirect(url_for('login'))
        except:
            flash("Username already exists")
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Save and Remove routes (updated for per-user saved list)
@app.route('/save', methods=['POST'])
@login_required
def save():
    bursary_name = request.form.get('name')
    bursary = next((b for b in all_bursaries if b['name'] == bursary_name), None)
    if bursary:
        if current_user.id not in user_saved:
            user_saved[current_user.id] = []
        if bursary not in user_saved[current_user.id]:
            user_saved[current_user.id].append(bursary)
    return redirect(url_for('home'))

@app.route('/remove', methods=['POST'])
@login_required
def remove():
    bursary_name = request.form.get('name')
    if current_user.id in user_saved:
        user_saved[current_user.id] = [b for b in user_saved[current_user.id] if b['name'] != bursary_name]
    return redirect(url_for('saved'))

@app.route('/saved')
@login_required
def saved():
    saved_list = user_saved.get(current_user.id, [])
    return render_template('saved.html', saved_bursaries=saved_list)

if __name__ == '__main__':
    app.run(debug=True)