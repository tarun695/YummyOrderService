from flask import Flask
from flask_migrate import Migrate
from config import Config
from extensions import db, bcrypt, jwt
from auth.routes import auth_bp
from customer.routes_customer import customer_bp
from Restaurant_owner.owner_routes import owner_bp
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Initialize migrate
migrate = Migrate()  

# Initialize limiter WITHOUT passing app here
# limiter = Limiter(
#     key_func=get_remote_address,       # Rate limit based on IP
#     default_limits=["1 per 10 seconds"]  # 1 request per 10 seconds per IP
# )

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    # Initialize limiter with app
    # limiter.init_app(app)

    # CORS setup
    CORS(
        app,
        resources={r"/api/*": {"origins": "http://localhost:5173"}},
        supports_credentials=True
    )

    # Blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(customer_bp, url_prefix="/api/customer")
    app.register_blueprint(owner_bp, url_prefix="/api/owner")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
