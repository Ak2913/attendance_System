from attendance import create_app
from flask import Flask, render_template,request, redirect, url_for
from flask_migrate import Migrate
from attendance.models import db

app = create_app()

migrate=Migrate(app,db)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        return f"Logged in as: {name}" 
    return render_template("login.html")




if __name__ == "__main__":
    app.run(debug=True)
