import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    DATABASE = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'database', 'travelintel.db')
    DALANI_API_URL = os.environ.get('DALANI_API_URL') or 'https://api.dalani.com/v1/bookings'
    DALANI_API_KEY = os.environ.get('DALANI_API_KEY') or 'your-dalani-api-key'
