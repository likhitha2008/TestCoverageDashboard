from flask import Flask, render_template
from parser import get_coverage_data

app = Flask(__name__)

@app.route("/")
def home():

    files, coverage = get_coverage_data()

    data = list(zip(files, coverage))

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)