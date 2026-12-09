
from flask import Flask

from app.config import Config
from app.extensions import db
from app import models


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Create database tables
    with app.app_context():
        db.create_all()

    # Home route
    @app.route("/")
    def home():
        return "Invoice Generator API is running!"

    # Register Customer API
    from app.routes.customers import customer_bp

    app.register_blueprint(
        customer_bp,
        url_prefix="/api/customers"
    )

    return app
