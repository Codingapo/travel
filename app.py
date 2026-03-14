from flask import Flask, render_template, jsonify
from flask_cors import CORS
from flasgger import Swagger
from config import Config
from routes.sales_routes import sales_bp
from routes.customer_routes import customer_bp
from routes.analytics_routes import analytics_bp
from routes.dalani_routes import dalani_bp
from routes.report_routes import report_bp

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Swagger configuration
app.config["SWAGGER"] = {
    "title": "TravelIntel AI API",
    "help_url": "https://travelintel.ai/docs",
    "uiversion": 3
}
swagger = Swagger(app)

# Register blueprints
app.register_blueprint(sales_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(analytics_bp)
app.register_blueprint(dalani_bp)
app.register_blueprint(report_bp)

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
