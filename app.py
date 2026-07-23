from flask import Flask, render_template, request
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form['username']
    password = request.form['password']

    with open("data.txt", "a") as file:
        file.write(f"Time: {datetime.datetime.now()}\n")
        file.write(f"Username: {username}\n")
        file.write(f"Password: {password}\n")
        file.write("-" * 30 + "\n")

    return "DONE YOUR DATE IS DONE PLESE WAIT 2 MIN"

if __name__ == '__main__':
    app.run(debug=True)