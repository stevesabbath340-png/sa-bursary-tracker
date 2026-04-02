from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    # Expanded list for IT + Engineering students
    all_bursaries = [
        {"name": "SITA Bursary", "field": "IT", "deadline": "1 April 2026"},
        {"name": "City of Ekurhuleni", "field": "Engineering", "deadline": "3 April 2026"},
        {"name": "NSFAS", "field": "All fields", "deadline": "Ongoing"},
        {"name": "ESKOM Bursary", "field": "Engineering", "deadline": "15 April 2026"},
        {"name": "SASOL Engineering Bursary", "field": "Engineering", "deadline": "30 April 2026"},
        {"name": "Microsoft SA IT Bursary", "field": "IT", "deadline": "10 April 2026"},
        {"name": "Anglo American Engineering", "field": "Engineering", "deadline": "20 April 2026"},
    ]

    # Get filter from URL (if user selects something)
    selected_field = request.args.get('field', 'All')

    if selected_field != 'All':
        filtered_bursaries = [b for b in all_bursaries if b['field'] == selected_field]
    else:
        filtered_bursaries = all_bursaries

    return render_template('index.html', 
                           bursaries=filtered_bursaries,
                           fields=['All', 'IT', 'Engineering'],
                           selected_field=selected_field)

if __name__ == '__main__':
    app.run(debug=True)