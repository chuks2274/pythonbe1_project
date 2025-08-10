from application import create_app # Import the function to create the Flask app instance
from application.extensions import db # Import the database instance 
from application.error_handlers import register_error_handlers # Import the function to add error handlers to the app

# Create Flask app via factory
app = create_app()

# Register global error handlers (404, 500, etc.)
register_error_handlers(app)  

# Use app context for safe DB operations
with app.app_context():
    # Create all DB tables from models if not exist
    db.create_all()

# Run app only if this is the main program
if __name__ == '__main__':
    # Start app in debug mode (auto-reload, show errors)
    app.run(debug=True)