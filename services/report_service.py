import pandas as pd
from datetime import datetime

class ReportService:
    def __init__(self, data_service, ai_service):
        self.data_service = data_service
        self.ai_service = ai_service

    def generate_weekly_report(self):
        sales_df = self.data_service.get_sales()
        forecast = self.ai_service.get_forecast(7)
        anomalies = self.ai_service.get_anomalies()
        
        total_revenue = sales_df['revenue'].sum()
        top_destinations = sales_df.groupby('destination')['revenue'].sum().sort_values(ascending=False).head(3).to_dict()
        
        report = {
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'summary': {
                'total_revenue': float(total_revenue),
                'top_destinations': top_destinations,
                'total_sales': len(sales_df)
            },
            'ai_insights': {
                'forecast_next_7_days': forecast,
                'detected_risks': anomalies
            }
        }
        
        return report
