from flask import Flask, render_template
from flask_login import LoginManager, UserMixin


login_manager = LoginManager()
login_manager.login_view = "index"


class User(UserMixin):
    """Minimal user model for Flask-Login; persistence comes later."""

    def __init__(self, user_id: str):
        self.id = user_id


@login_manager.user_loader
def load_user(user_id: str):
    return None


def create_app() -> Flask:
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "dev-secret-change-in-production"

    login_manager.init_app(app)

    # C7: menyu, vəzifə adı və növbə nişanı üçün şablon dəyişənləri
    from . import sablon
    sablon.qos(app)
     # D3: zavod planı (/plan)
    from .plan import bp as plan_bp
    app.register_blueprint(plan_bp)

    @app.route("/")
    def index():
        return render_template("index.html")

    return app


app = create_app()