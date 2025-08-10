from flask import Flask # Import Flask class to create the Flask application
from .extensions import db, ma, cache, limiter, migrate # Import extensions like database, Marshmallow, cache, rate limiter, and migration tool
# Import blueprints (modular route groups) for mechanics, customers, service tickets, and inventory
from .blueprints.mechanic import mechanic_bp
from .blueprints.customer import customer_bp
from .blueprints.service_ticket import service_ticket_bp
from .blueprints.inventory import inventory_bp
from .models import * # Import all models (database tables)


# Create and configure Flask app
def create_app():
    
    # Create Flask app
    app = Flask(__name__)

    # Load config from config.py's Config class
    app.config.from_object('config.Config')

    # Initialize Flask extensions
    db.init_app(app)          
    ma.init_app(app)          
    migrate.init_app(app, db)   
    cache.init_app(app)       
    limiter.init_app(app)     

    # Register blueprints with URL prefixes to organize routes
    app.register_blueprint(mechanic_bp, url_prefix='/mechanics')           
    app.register_blueprint(customer_bp, url_prefix='/customers')           
    app.register_blueprint(service_ticket_bp, url_prefix='/service-tickets')   
    app.register_blueprint(inventory_bp, url_prefix='/inventory')         

    # Return Flask app instance
    return app