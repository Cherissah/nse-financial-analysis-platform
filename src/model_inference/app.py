from flask import Flask, request, jsonify
import joblib
import pandas as pd
import numpy as np
import logging
from prometheus_client import Counter, Histogram, generate_latest

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Metrics
PREDICTION_COUNTER = Counter('predictions_total', 'Total number of predictions')
LATENCY_HISTOGRAM = Histogram('prediction_latency_seconds', 'Latency of predictions')

# Load model
model = joblib.load("models/stock_model.pkl")

@app.route('/predict', methods=['POST'])
@LATENCY_HISTOGRAM.time()
def predict():
    """Predict stock price movement."""
    try:
        data = request.get_json()
        df = pd.DataFrame(data)
        
        prediction = model.predict(df)
        probability = model.predict_proba(df)[:, 1]
        
        PREDICTION_COUNTER.inc()
        
        return jsonify({
            'prediction': prediction.tolist(),
            'probability': probability.tolist()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/metrics')
def metrics():
    """Expose Prometheus metrics."""
    return generate_latest()

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
