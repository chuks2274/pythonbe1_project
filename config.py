import os # Import os module to access environment variables
from dotenv import load_dotenv # Import function to load environment variables from a .env file

# Load environment variables from .env
load_dotenv()

# Flask app configuration class
class Config:
    # Database URL from environment variables
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')

    # Disable SQLAlchemy event system to improve performance
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Get secret key from env or default to 'supersecret'
    SECRET_KEY = os.getenv('SECRET_KEY', 'supersecret')

    # Use simple in-memory cache to speed up requests
    CACHE_TYPE = "SimpleCache"