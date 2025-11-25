
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager=LoginManager()
login_manager.login_view="auth.login"
login_manager.login_message=None

def create_app():
    app=Flask(__name__, instance_relative_config=False)
    app.config.from_object("config.config")

    db.init_app(app)
    login_manager.init_app(app)

    from .auth.routes import auth_bp
    from .dashboard.routes import dashboard_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auth_bp)



from .models import User 
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
    