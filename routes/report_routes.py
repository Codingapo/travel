from flask import Blueprint, jsonify
from services.data_service import DataService
from services.ai_service import AIService
from services.report_service import ReportService
from config import Config

report_bp = Blueprint('reports', __name__)
data_service = DataService(Config.DATABASE)
ai_service = AIService(data_service)
report_service = ReportService(data_service, ai_service)

@report_bp.route("/api/reports", methods=["GET"])
def get_report():
    """
    Generate a weekly analytics report
    This endpoint generates a comprehensive weekly report including sales summary, forecast, and anomaly detection.
    ---
    responses:
      200:
        description: A detailed weekly analytics report.
        schema:
          type: object
          properties:
            generated_at:
              type: string
              format: date-time
            summary:
              type: object
              properties:
                total_revenue:
                  type: number
                top_destinations:
                  type: object
                total_sales:
                  type: integer
            ai_insights:
              type: object
              properties:
                forecast_next_7_days:
                  type: array
                  items:
                    type: object
                    properties:
                      date:
                        type: string
                        format: date
                      predicted_revenue:
                        type: number
                detected_risks:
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
    report = report_service.generate_weekly_report()
    return jsonify(report)
