from flask import Flask, render_template

app = Flask(__name__)

# This tells Flask to look for the "home" page (/)
@app.route('/')
def home():
    return render_template('valentine.html')

if __name__ == '__main__':
    app.run(debug=True)