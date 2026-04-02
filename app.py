from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    bursaries = [
        {"name": "SITA Bursary", "field": "IT", "deadline": "1 April 2026"},
        {"name": "City of Ekurhuleni", "field": "Engineering", "deadline": "3 April 2026"},
        {"name": "NSFAS", "field": "All fields", "deadline": "Ongoing"},
    ]
    return render_template('index.html', bursaries=bursaries)

if __name__ == '__main__':
    app.run(debug=True)