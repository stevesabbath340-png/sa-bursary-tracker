from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import requests
from bs4 import BeautifulSoup
import json
import os

app = Flask(__name__)
app.secret_key = "sa-bursary-tracker-secret-2026"   # This fixes the session error

DATA_FILE = 'saved_bursaries.json'

def load_saved():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_to_file(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

saved_bursaries = load_saved()

all_bursaries = [
    {"name": "SITA Bursary", "field": "Science / IT", "deadline": "1 April 2026", "link": "https://www.sita.co.za/careers/bursaries"},
    {"name": "City of Ekurhuleni", "field": "Engineering", "deadline": "3 April 2026", "link": "https://www.ekurhuleni.gov.za/bursaries"},
    {"name": "NSFAS", "field": "All Faculties", "deadline": "Ongoing", "link": "https://www.nsfas.org.za"},
    {"name": "ESKOM Bursary", "field": "Engineering", "deadline": "15 April 2026", "link": "https://www.eskom.co.za/bursaries"},
    {"name": "SASOL Engineering Bursary", "field": "Engineering", "deadline": "30 April 2026", "link": "https://www.sasol.com/careers/bursaries"},
    {"name": "Anglo American Engineering", "field": "Engineering", "deadline": "20 April 2026", "link": "https://www.angloamerican.com/careers/bursaries"},
    {"name": "Funza Lushaka Teaching Bursary", "field": "Education", "deadline": "31 January 2027", "link": "https://www.funzalushaka.doe.gov.za"},
    {"name": "Creative Arts Bursary (NAC)", "field": "Creative Arts", "deadline": "15 March 2027", "link": "https://www.nac.org.za"},
    {"name": "Law Society Bursary", "field": "Law", "deadline": "30 April 2027", "link": "https://www.lssa.org.za"},
]

def is_future_deadline(deadline_str):
    if "Ongoing" in deadline_str or "ongoing" in deadline_str.lower():
        return True
    try:
        deadline_date = datetime.strptime(deadline_str, "%d %B %Y").date()
        return deadline_date >= datetime.now().date()
    except:
        return True

def scrape_new_bursaries():
    try:
        url = "https://www.zabursaries.co.za/category/closing-soon/"
        headers = {"User-Agent": "Mozilla/5.0 (compatible; SA-Bursary-Tracker/1.0)"}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        new_bursaries = []
        items = soup.find_all(['h2', 'h3', 'strong'])

        for item in items:
            text = item.get_text().strip()
            if len(text) < 15 or "bursary" not in text.lower():
                continue
            name = text.split('(')[0].strip() if '(' in text else text
            new_bursaries.append({
                "name": name,
                "field": "Various Faculties",
                "deadline": "Check site",
                "link": url
            })
        return new_bursaries[:10]
    except:
        return []

@app.route('/')
def home():
    global all_bursaries, saved_bursaries

    all_bursaries = [b for b in all_bursaries if is_future_deadline(b['deadline'])]
    saved_bursaries = [b for b in saved_bursaries if is_future_deadline(b['deadline'])]
    save_to_file(saved_bursaries)

    selected_field = request.args.get('field', 'All Faculties')
    
    if selected_field != 'All Faculties':
        filtered = [b for b in all_bursaries if b['field'] == selected_field]
    else:
        filtered = all_bursaries

    return render_template('index.html', 
                           bursaries=filtered,
                           fields=['All Faculties', 'Engineering', 'Education', 'Creative Arts', 
                                   'Law', 'Medicine / Health Sciences', 'Business / Commerce', 
                                   'Humanities / Social Sciences', 'Science / IT'],
                           selected_field=selected_field,
                           saved_count=len(saved_bursaries))

@app.route('/update', methods=['POST'])
def update():
    new_ones = scrape_new_bursaries()
    added = 0
    for b in new_ones:
        if b not in all_bursaries:
            all_bursaries.append(b)
            added += 1
    flash(f"Updated! Added {added} new bursaries.")
    return redirect(url_for('home'))

@app.route('/save', methods=['POST'])
def save():
    bursary_name = request.form.get('name')
    bursary = next((b for b in all_bursaries if b['name'] == bursary_name), None)
    if bursary and bursary not in saved_bursaries:
        saved_bursaries.append(bursary)
        save_to_file(saved_bursaries)
    return redirect(url_for('home'))

@app.route('/remove', methods=['POST'])
def remove():
    bursary_name = request.form.get('name')
    global saved_bursaries
    saved_bursaries = [b for b in saved_bursaries if b['name'] != bursary_name]
    save_to_file(saved_bursaries)
    return redirect(url_for('saved'))

@app.route('/saved')
def saved():
    return render_template('saved.html', saved_bursaries=saved_bursaries)

if __name__ == '__main__':
    app.run(debug=True)