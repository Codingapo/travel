from flask import Blueprint, jsonify
from services.data_service import DataService
from config import Config

customer_bp = Blueprint('customers', __name__)
data_service = DataService(Config.DATABASE)

@customer_bp.route("/api/customers", methods=["GET"])
def get_customers():
    """
    Get all customer data
    This endpoint returns a list of all customer records.
    ---
    responses:
      200:
        description: A list of customer records
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              name:
                type: string
              age:
                type: integer
              country:
                type: string
              spending:
                type: number
    """
    customer_df = data_service.get_customers()
    return jsonify(customer_df.to_dict(orient='records'))
