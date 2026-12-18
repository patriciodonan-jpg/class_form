import csv
import os
from flask import Flask, render_template, request

FILENAME = 'submissions.csv'


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('landing.html')

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/review', methods=['POST'])
def review():
    return render_template('submit.html',
        name=request.form['name'],
        index=request.form['index'],
        ghid=request.form['ghid'],
        que1=request.form['que1'],
        que2=request.form['que2'],
        phone=request.form['phone'])

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    index = request.form['index']
    ghid = request.form['ghid']
    que1 = request.form['que1']
    que2 = request.form['que2']
    phone = request.form['phone']
    
    file_exists = os.path.exists(FILENAME)

    with open(FILENAME, 'a', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        if not file_exists:
            writer.writerow(['Name', 'Index Number', 'Ghana Card ID', 'Scholarship', 'Disabilities', 'Phone Number'])
        writer.writerow([name, index, ghid, que1, que2, phone])

    return render_template('thanks.html', name=name)
     
    
    
if __name__ == "__main__":
    app.run(debug=False)