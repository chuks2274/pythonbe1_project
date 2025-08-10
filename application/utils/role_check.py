from flask import jsonify # Import jsonify to send JSON responses
from application.models import Mechanic, Customer # Import Mechanic and Customer models from your application


# Check if current user is a mechanic
def mechanic_required(current_user_id):
    
    # Get Mechanic by current_user_id from database
    mechanic = Mechanic.query.get(current_user_id)

    # Return None and 403 error if mechanic not found
    if not mechanic:
        return None, (jsonify({"error": "Only mechanics can perform this action"}), 403)

    # Return mechanic object and no error if found
    return mechanic, None


# Check if current user is a customer
def customer_required(current_user_id):
    
    # Get Customer by current_user_id from database
    customer = Customer.query.get(current_user_id)

    # Return None and 403 error if customer not found
    if not customer:
        return None, (jsonify({"error": "Only customers can perform this action"}), 403)

    # Return customer object and no error if found
    return customer, None