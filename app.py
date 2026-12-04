from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask"

@app.route("/about")
def about():
    return "Welcome to about page"

@app.route("/user/<name>")
def user(name):
    return f"Hello {name}"


# Multiple dynamic parameter
@app.route("/student/<name>/<roll>")
def student(name, roll):
    return f"Hello {name} with roll no {roll}"




if __name__ == "__main__":
    app.run(debug=True)

