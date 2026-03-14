from flask import Blueprint, jsonify, request
import requests
from services.data_service import DataService
from config import Config

dalani_bp = Blueprint('dalani', __name__)
data_service = DataService(Config.DATABASE)

@dalani_bp.route("/api/dalani/webhook", methods=["POST"])
def dalani_webhook():
    """
    Dalani Booking Webhook
    Receives real-time booking details from Dalani and processes them.
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - booking_id
            - customer_name
            - destination
            - amount
          properties:
            booking_id:
              type: string
              description: Unique identifier for the booking from Dalani.
            customer_name:
              type: string
              description: Name of the customer.
            destination:
              type: string
              description: Travel destination.
            amount:
              type: number
              description: Booking amount.
            status:
              type: string
              description: Current status of the booking (e.g., 'confirmed', 'pending').
              default: received
    responses:
      200:
        description: Booking received and processed successfully.
        schema:
          type: object
          properties:
            status:
              type: string
              example: success
            message:
              type: string
      400:
        description: Invalid data received.
    """
    data = request.json
    if not data:
        return jsonify({'error': 'No data received'}), 400

    # Extract booking details
    dalani_id = data.get('booking_id')
    customer_name = data.get('customer_name')
    destination = data.get('destination')
    amount = data.get('amount')
    status = data.get('status', 'received')

    # Save to database
    data_service.add_booking(dalani_id, customer_name, destination, amount, status)

    # Send details back to Dalani (as requested)
    try:
        callback_data = {
            'booking_id': dalani_id,
            'status': 'processed',
            'agent': 'TravelIntel AI',
            'message': f'Booking for {customer_name} to {destination} received and processed.'
        }
        # In a real scenario, this would be a real endpoint on Dalani's side
        # response = requests.post(Config.DALANI_API_URL, json=callback_data, headers={'X-API-KEY': Config.DALANI_API_KEY})
        # For this demo, we'll just log it
        print(f"Sending callback to Dalani: {callback_data}")
    except Exception as e:
        print(f"Error sending callback to Dalani: {e}")

    return jsonify({'status': 'success', 'message': 'Booking received and processed'}), 200

@dalani_bp.route("/api/bookings", methods=["GET"])
def get_bookings():
    """
    Get all Dalani bookings
    Returns a list of all bookings received from Dalani.
    ---
    responses:
      200:
        description: A list of Dalani booking records.
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              dalani_booking_id:
                type: string
              customer_name:
                type: string
              destination:
                type: string
              amount:
                type: number
              status:
                type: string
              received_at:
                type: string
                format: date-time
              processed_at:
                type: string
                format: date-time
    """
    import sqlite3
    conn = sqlite3.connect(Config.DATABASE)
    import pandas as pd
    df = pd.read_sql_query("SELECT * FROM bookings", conn)
    conn.close()
    return jsonify(df.to_dict(orient='records'))
