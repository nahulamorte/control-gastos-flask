from flask import Flask

app = Flask(__name__)

@app.route('/')

def my_first_function():
    return "Lara, "

app.run(debug = True, host='127.0.0.1', port= 5000)
