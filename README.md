# TravelIntel AI Business Assistant

## Overview

TravelIntel AI is a business assistant designed for travel agencies to analyze their business data using artificial intelligence and generate actionable insights. This system provides demand forecasting, customer segmentation, and anomaly detection capabilities, along with a real-time integration for booking platforms like Dalani.

## Features

- **Data Analysis**: Track sales, customer, and review data.
- **AI-Powered Insights**:
    - **Demand Forecasting**: Predict future travel demand using Linear Regression.
    - **Customer Segmentation**: Group customers by spending behavior and travel frequency using K-Means clustering.
    - **Anomaly Detection**: Identify unusual spikes or drops in revenue using Z-score method.
- **Real-time Dalani Integration**: Receive and process booking details from Dalani via a webhook, and send back processing confirmations.
- **Interactive Dashboard**: Visualize key metrics, forecasts, segments, and risk alerts using Chart.js.
- **API Endpoints**: A comprehensive RESTful API for data interaction and AI insights.
- **Automated Reports**: Generate weekly analytics reports.
- **Security**: Basic authentication using Flask sessions.
- **API Documentation**: Interactive API documentation using Swagger/OpenAPI.

## Technology Stack

- **Backend**: Python 3.11, Flask
- **Database**: SQLite
- **Machine Learning**: scikit-learn, pandas, numpy
- **Frontend**: HTML, CSS, JavaScript, Chart.js
- **API Documentation**: Swagger / OpenAPI
- **Testing**: pytest

## Project Structure

```
travelintel-ai/
│
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── README.md               # Project README
│
├── database/
│   ├── init_db.py          # Database initialization and sample data
│   └── travelintel.db      # SQLite database file
│
├── models/
│   ├── forecasting_model.py # Demand forecasting model
│   ├── clustering_model.py  # Customer segmentation model
│   └── anomaly_detection.py # Anomaly detection model
│
├── routes/
│   ├── sales_routes.py      # API routes for sales data
│   ├── customer_routes.py   # API routes for customer data
│   ├── analytics_routes.py  # API routes for AI analytics
│   ├── dalani_routes.py     # API routes for Dalani integration
│   └── report_routes.py     # API routes for reports
│
├── services/
│   ├── ai_service.py        # AI model integration service
│   ├── data_service.py      # Database interaction service
│   └── report_service.py    # Report generation service
│
├── templates/
│   └── dashboard.html      # Frontend dashboard HTML
│
├── static/
│   ├── css/
│   │   └── style.css       # Custom CSS styles
│   └── js/
│       └── dashboard.js    # JavaScript for dashboard interactivity and Chart.js
│
├── tests/
│   └── test_api.py         # Pytest API tests
│
└── simulate_dalani.py      # Script to simulate Dalani bookings
```

## Setup and Installation

To get the project up and running, follow these steps:

1.  **Clone the repository (if applicable) or navigate to the project directory:**

    ```bash
    cd travelintel-ai
    ```

2.  **Install Python dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Initialize the database and populate with sample data:**

    ```bash
    python database/init_db.py
    ```

4.  **Run the Flask application:**

    ```bash
    python app.py
    ```

    The application will be accessible at `http://127.0.0.1:5000/` (or `http://localhost:5000/`).
    The API documentation will be available at `http://127.0.0.1:5000/apidocs/`.

## Usage

-   **Access the Dashboard**: Open your web browser and navigate to `http://127.0.0.1:5000/` to view the interactive dashboard with AI insights.
-   **Explore the API**: Visit `http://127.0.0.1:5000/apidocs/` for interactive API documentation (Swagger UI).
-   **Simulate Dalani Bookings**: While the Flask app is running, open a new terminal and run:

    ```bash
    python simulate_dalani.py
    ```

    This script will send sample booking data to your running Flask application's Dalani webhook, and you should see the updates on the dashboard in real-time.

## Testing

To run the API tests using pytest:

```bash
pytest tests/test_api.py
```

## Configuration

Edit `config.py` to change database path or Dalani API settings. Environment variables `SECRET_KEY`, `DALANI_API_URL`, and `DALANI_API_KEY` can also be set.

## API Endpoints

-   `GET /api/sales`: Returns all sales data.
-   `POST /api/sales`: Adds a new sale.
-   `GET /api/customers`: Returns all customers.
-   `GET /api/forecast`: Predicts travel demand.
-   `GET /api/segment`: Segments customers.
-   `GET /api/anomaly`: Detects revenue anomalies.
-   `GET /api/reports`: Generates automated analytics reports.
-   `POST /api/dalani/webhook`: Receives real-time booking data from Dalani.
-   `GET /api/bookings`: Returns all bookings received from Dalani.
