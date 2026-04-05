# SA Bursary Tracker 2026

A clean and practical web application that helps South African students from **any faculty** find, filter, save, and track bursaries for 2026.

## 🎯 Purpose
This tool solves a real problem faced by many students: keeping track of bursary deadlines across different faculties. It is designed to be useful for students applying to any degree programme (Engineering, Education, Creative Arts, Law, Medicine, Business, Humanities, Science/IT, etc.).

## ✨ Features
- Browse bursaries from **any faculty**
- Filter by faculty (Engineering, Education, Creative Arts, Law, etc.)
- Live search bar (search by name, faculty or deadline)
- Save and remove bursaries
- Automatic removal of past-due bursaries
- "Update Bursary List" button to fetch new/upcoming bursaries
- Clickable links to official bursary pages (on Saved page)
- Clean, responsive design with navigation bar

## 🛠️ Technologies Used
- **Backend**: Python + Flask
- **Frontend**: HTML + CSS + Jinja2
- **Search & Filtering**: JavaScript
- **Data Storage**: JSON file
- **Scraping**: BeautifulSoup + requests (light & ethical)

## 📸 Screenshots

![Home Page](screenshot-home.png)

![My Saved Bursaries](screenshot-saved.png)

## 🚀 How to Run Locally
```bash
git clone https://github.com/stevesabbath340-png/sa-bursary-tracker.git
cd sa-bursary-tracker
pip install flask requests beautifulsoup4
python app.py