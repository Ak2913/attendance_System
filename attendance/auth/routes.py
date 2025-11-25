from flask import Blueprint, render_template, redirect, url_for, flash,request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy import or_, func
from attendance.models import db, User
from attendance.forms import LoginForm, RegistrationForm

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/login", methods=["GET","POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard')) 
    form = LoginForm()
    if form.validate_on_submit():
         user= User.query.filter_by(email=form.email.data).first()

         if user and check_password_hash(user.password_hash,form.password_hash.data):
                login_user(user)
                return redirect(url_for('dashboard.dashboard'))
         else:
                flash("Invalid email or password","danger")
    return render_template("login.html",form=form)

@auth_bp.route("/register",methods=["GET","POST"])
def register():
     if request.method=="POST":
        name = request.form.get('name').strip()
        email = request.form.get('email').strip()
        role = request.form.get('role').strip()
        password = request.form.get('password').strip()
        confirm_password = request.form.get('confirm_password').strip() 

        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for("auth.register"))

        hashed_pw = generate_password_hash(password)
        new_user = User(name=name, email=email, role=role, password_hash=hashed_pw)
        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful!", "success")
        return redirect(url_for("auth.login"))

     return render_template("register.html")

            
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))