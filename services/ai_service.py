from models.forecasting_model import DemandForecaster
from models.clustering_model import CustomerSegmenter
from models.anomaly_detection import AnomalyDetector

class AIService:
    def __init__(self, data_service):
        self.data_service = data_service

    def get_forecast(self, days=30):
        sales_df = self.data_service.get_sales()
        forecaster = DemandForecaster(sales_df)
        return forecaster.train_and_predict(days)

    def get_customer_segments(self):
        customer_df = self.data_service.get_customers()
        segmenter = CustomerSegmenter(customer_df)
        return segmenter.segment_customers()

    def get_anomalies(self, threshold=2.0):
        sales_df = self.data_service.get_sales()
        detector = AnomalyDetector(sales_df)
        return detector.detect_anomalies(threshold)
