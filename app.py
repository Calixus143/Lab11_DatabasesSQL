from flask import Flask

app = Flask(__name__)

@app.route("/")
def dashboard():
    return """
    <h1>Student Dashboard</h1>
    <p>Michael Joel T. Talacay</p>
    <p>BS ECE - Year 1</p>
    """

if __name__ == "__main__":
    app.run(debug=True)