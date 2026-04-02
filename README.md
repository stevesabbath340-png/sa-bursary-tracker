# SA Bursary Tracker 2026

A clean web application built to help South African students in **IT** and **Engineering** find, filter, save, and manage bursaries for 2026.

## 🎯 Project Purpose
This tool solves a real problem: finding and keeping track of bursary deadlines. It is designed specifically for students applying to BSc IT and Engineering programmes.

## ✨ Key Features
- User registration and login system
- Filter bursaries by field (All / IT / Engineering)
- Save and remove bursaries (per user)
- Persistent storage (data survives app restart)
- Direct links to official bursary pages on the Saved page
- Clean, responsive navigation bar

## 🛠️ Technologies Used
- **Backend**: Python + Flask
- **Frontend**: HTML + CSS + Jinja2
- **Authentication**: Flask-Login + SQLite
- **Storage**: JSON + SQLite

## 📸 Screenshots

![Home Page - Bursary List](screenshot-home.png)

![My Saved Bursaries Page](screenshot-saved.png)

![Login Page](screenshot-login.png)

## 🚀 How to Run Locally
```bash
git clone https://github.com/YOUR-USERNAME/sa-bursary-tracker.git
cd sa-bursary-tracker
pip install flask flask-login werkzeug
python app.py