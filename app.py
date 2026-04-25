from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd
from simulate_data import simulate_wafer_data
from analysis import (
    calculate_yield,
    get_statistics,
    detect_outliers,
    get_wafer_map,
    get_fail_distribution
)

app = Flask(__name__)
CORS(app)  # allow React frontend to call this API

# Generate data once when server starts
df = simulate_wafer_data(num_chips=500)

@app.route('/api/yield', methods=['GET'])
def yield_data():
    return jsonify(calculate_yield(df))

@app.route('/api/statistics', methods=['GET'])
def statistics():
    return jsonify(get_statistics(df))

@app.route('/api/outliers', methods=['GET'])
def outliers():
    return jsonify(detect_outliers(df))

@app.route('/api/wafermap', methods=['GET'])
def wafer_map():
    return jsonify(get_wafer_map(df))

@app.route('/api/failures', methods=['GET'])
def failures():
    return jsonify(get_fail_distribution(df))

@app.route('/api/summary', methods=['GET'])
def summary():
    """All data in one call for the dashboard"""
    return jsonify({
        'yield':      calculate_yield(df),
        'statistics': get_statistics(df),
        'outliers':   detect_outliers(df),
        'wafermap':   get_wafer_map(df),
        'failures':   get_fail_distribution(df),
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)