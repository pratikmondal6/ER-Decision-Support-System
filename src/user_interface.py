from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
from src.data_processing import preprocess_data
from src.decision_support import make_decision

app = Flask(__name__)

# Load the trained classification model
model = joblib.load('model.joblib')

@app.route('/')
def index():
    """Serve the dashboard homepage"""
    return render_template('index.html')  # Render the dashboard HTML page

@app.route('/predict', methods=['POST'])
def predict():
    """Handle POST requests to predict patient conditions"""
    data = request.form  # Collect the form data from the dashboard
    # Convert the form data into a DataFrame
    df = pd.DataFrame([data])

    # Preprocess data before prediction
    processed_data = preprocess_data(df)

    # Make decision based on the model's prediction
    risk_score, alert = make_decision(model, processed_data)

    # Return the prediction and alert as a JSON response
    return jsonify({'risk_score': risk_score, 'alert': alert})

if __name__ == '__main__':
    app.run(debug=True)
