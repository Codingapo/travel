from flask import Blueprint, jsonify, request
from services.data_service import DataService
from config import Config

sales_bp = Blueprint('sales', __name__)
data_service = DataService(Config.DATABASE)

@sales_bp.route('/api/sales', methods=['GET'])
def get_sales():
    """
    Get all sales data
    This endpoint returns a list of all sales records.
    ---
    responses:
      200:
        description: A list of sales records
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              destination:
                type: string
              package:
                type: string
              revenue:
                type: number
              booking_date:
                type: string
    """
    sales_df = data_service.get_sales()
    return jsonify(sales_df.to_dict(orient='records'))

@sales_bp.route('/api/sales', methods=['POST'])
def add_sale():
    """
    Add a new sale record
    This endpoint allows adding a new sales record to the database.
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - destination
            - package
            - revenue
            - booking_date
          properties:
            destination:
              type: string
              description: The travel destination.
            package:
              type: string
              description: The travel package type.
            revenue:
              type: number
              description: The revenue generated from the sale.
            booking_date:
              type: string
              format: date
              description: The date of the booking (YYYY-MM-DD).
    responses:
      201:
        description: Sale added successfully
        schema:
          type: object
          properties:
            status:
              type: string
              example: success
      400:
        description: Invalid input
    """
    data = request.json
    data_service.add_sale(
        data['destination'],
        data['package'],
        data['revenue'],
        data['booking_date']
    )
    return jsonify({'status': 'success'}), 201
