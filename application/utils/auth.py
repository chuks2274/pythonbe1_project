import os # Import operating system module to access environment variables
import jwt # Import jwt library to encode and decode JSON Web Tokens
from datetime import datetime, timedelta # Import datetime classes to handle token expiration times
from functools import wraps # Import wraps decorator to preserve function metadata when creating decorators
from flask import request, jsonify # Import request and jsonify from Flask to get HTTP request data and send JSON responses


# Get secret key or default to 'supersecret'
SECRET_KEY = os.getenv('SECRET_KEY', 'supersecret')


# Create JWT token for given user ID
def encode_token(user_id):
    # Prepare JWT payload with user ID and expiry
    payload = {
        'user_id': user_id,                             
        'exp': datetime.utcnow() + timedelta(hours=1)  
    }
    # Encode payload as JWT with secret key (HS256)
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')


# Decorator requiring valid JWT for protected routes
def token_required(f):
    @wraps(f)   
    def decorated(*args, **kwargs):
        token = None

        # Check for Authorization header with Bearer token
        if 'Authorization' in request.headers:
            # Extract token from "Bearer <token>" Authorization header
            token = request.headers['Authorization'].split(" ")[1]

        # Return 401 error if token is missing
        if not token:
            return jsonify({'message': 'Token is missing'}), 401

        try:
            # Decode JWT payload using secret key
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            
            # Get user_id from token payload
            current_user_id = data['user_id']
            
        except jwt.ExpiredSignatureError:
            # Token has expired; return error message and 401 status
            return jsonify({'message': 'Token expired'}), 401
        
        except jwt.InvalidTokenError:
            # Token is invalid or malformed; return error message and 401 status
            return jsonify({'message': 'Invalid token'}), 401

        # Call wrapped function with current_user_id
        return f(current_user_id, *args, **kwargs)

    # Return the decorated function
    return decorated