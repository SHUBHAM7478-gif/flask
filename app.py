from flask import Flask, render_template, request, redirect, flash, url_for


app = Flask(__name__)
app.secret_key="Change-this-in-prod"


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"),404


@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"),500

@app.route('/test')
def test_500():
    result =10/0
    return str(result)

@app.route("/")
def home():
    name= "Shubham"
    course = "B.Tech"
    city = "Bishnupur"
    is_logged = True
    return render_template(
        "index.html", 
        name=name,
        course = course,
        city = city, 
        is_logged=is_logged
    )

@app.route("/about")
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    email=None
    if request.method=='POST':
        name=request.form.get('name')
        email=request.form.get('email')
        subject=request.form.get('subject')
        message=request.form.get('message')

        print('name: ', name)
        print('email: ', email)
        print('subject: ', subject)
    return render_template('contact.html', name=name)


@app.route('/register', methods=['GET', 'POST'])
def register():
    First_Name=None
    Lirst_Name=None
    Email=None
   
    Age=None
    if request.method=='POST':
        First_Name=request.form.get('first_name',"").strip()
        Last_Name=request.form.get('last_name',"").strip()
        Email=request.form.get('email',"").strip()
        Age=request.form.get('age')

        if not First_Name or not Last_Name:
            return "Name is Required"
        if not Email:
            return "Email is Required"
        if not Age:
            return "Age is Required"
        if not Age.isdigit():
            return "Age must be a Number"
        if int(Age)<18:
            return "Age must be greater than 18"
        flash("Registration Successful")
    return render_template('registration.html')


if __name__ == "__main__":
    app.run(debug=True)

