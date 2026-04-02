from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

DATA_FILE = 'saved_bursaries.json'

# Load saved bursaries from file (if exists)
def load_saved():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

# Save to file
def save_to_file():
    with open(DATA_FILE, 'w') as f:
        json.dump(saved_bursaries, f)

saved_bursaries = load_saved()

all_bursaries = [
    {"name": "SITA Bursary", "field": "IT", "deadline": "1 April 2026", "link": "https://www.sita.co.za/careers/bursaries"},
    {"name": "City of Ekurhuleni", "field": "Engineering", "deadline": "3 April 2026", "link": "https://www.ekurhuleni.gov.za/bursaries"},
    {"name": "NSFAS", "field": "All fields", "deadline": "Ongoing", "link": "https://www.nsfas.org.za"},
    {"name": "ESKOM Bursary", "field": "Engineering", "deadline": "15 April 2026", "link": "https://www.eskom.co.za/bursaries"},
    {"name": "SASOL Engineering Bursary", "field": "Engineering", "deadline": "30 April 2026", "link": "https://www.sasol.com/bursaries"},
    {"name": "Microsoft SA IT Bursary", "field": "IT", "deadline": "10 April 2026", "link": "https://www.microsoft.com/sa/bursaries"},
    {"name": "Anglo American Engineering", "field": "Engineering", "deadline": "20 April 2026", "link": "https://www.angloamerican.com/bursaries"},
    # ... add link for others
]


@app.route('/')
def home():
    selected_field = request.args.get('field', 'All')
    
    if selected_field != 'All':
        filtered = [b for b in all_bursaries if b['field'] == selected_field]
    else:
        filtered = all_bursaries

    return render_template('index.html', 
                           bursaries=filtered,
                           fields=['All', 'IT', 'Engineering'],
                           selected_field=selected_field,
                           saved_count=len(saved_bursaries))

@app.route('/save', methods=['POST'])
def save():
    bursary_name = request.form.get('name')
    bursary = next((b for b in all_bursaries if b['name'] == bursary_name), None)
    if bursary and bursary not in saved_bursaries:
        saved_bursaries.append(bursary)
        save_to_file()
    return redirect(url_for('home'))

@app.route('/remove', methods=['POST'])
def remove():
    bursary_name = request.form.get('name')
    global saved_bursaries
    saved_bursaries = [b for b in saved_bursaries if b['name'] != bursary_name]
    save_to_file()
    return redirect(url_for('saved'))

@app.route('/saved')
def saved():
    return render_template('saved.html', saved_bursaries=saved_bursaries)

if __name__ == '__main__':
    app.run(debug=True)