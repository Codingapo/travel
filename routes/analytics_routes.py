from flask import Blueprint, jsonify, request
from services.data_service import DataService
from services.ai_service import AIService
from config import Config

analytics_bp = Blueprint('analytics', __name__)
data_service = DataService(Config.DATABASE)
ai_service = AIService(data_service)

@analytics_bp.route("/api/forecast", methods=["GET"])
def get_forecast():
    """
    Get travel demand forecast
    This endpoint predicts future travel demand based on historical sales data.
    ---
    parameters:
      - name: days
        in: query
        type: integer
        default: 30
        description: Number of days to forecast into the future.
    responses:
      200:
        description: A list of forecasted revenue for upcoming days.
        schema:
          type: array
          items:
            type: object
            properties:
              date:
                type: string
                format: date
              predicted_revenue:
                type: number
    """
    days = int(request.args.get('days', 30))
    forecast = ai_service.get_forecast(days)
    return jsonify(forecast)

@analytics_bp.route("/api/segment", methods=["GET"])
def get_segment():
    """
    Get customer segments
    This endpoint uses K-Means clustering to segment customers based on their behavior.
    ---
    responses:
      200:
        description: A list of customers with their assigned segments.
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
              cluster:
                type: integer
              segment_name:
                type: string
    """
    segments = ai_service.get_customer_segments()
    return jsonify(segments)

@analytics_bp.route("/api/anomaly", methods=["GET"])
def get_anomaly():
    """
    Detect revenue anomalies
    This endpoint uses Z-score anomaly detection to identify unusual spikes or drops in revenue.
    ---
    parameters:
      - name: threshold
        in: query
        type: number
        default: 2.0
        description: Z-score threshold for anomaly detection.
    responses:
      200:
        description: A list of detected anomalies.
        schema:
          type: array
          items:
            type: object
            properties:
              date:
                type: string
                format: date
              revenue:
                type: number
              z_score:
                type: number
              type:
                type: string
    """
    threshold = float(request.args.get('threshold', 2.0))
    anomalies = ai_service.get_anomalies(threshold)
    return jsonify(anomalies)
