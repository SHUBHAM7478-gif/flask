from flask import Flask
from uuid import UUID
app = Flask(__name__)

#INTEGER CONVERTER
@app.route("/user/<int:id>")
def user(id):
    return f"USER ID: {id}"

# Simple float 
@app.route("/price/<float:val>")
def Price(val):
    return f"Price: {val}"

@app.route("/student/<uuid:user_id>")
def student(user_id):
    return str(user_id)


if __name__ == "__main__":
    app.run(debug=True)