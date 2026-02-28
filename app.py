import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load the model
with open('model/predictor.pickle', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract features in correct order
        features = [
            float(data['ram']),
            float(data['weight']),
            int(data['touchscreen']),
            int(data['ips']),
            int(data['company_acer']),
            int(data['company_apple']),
            int(data['company_asus']),
            int(data['company_dell']),
            int(data['company_hp']),
            int(data['company_lenovo']),
            int(data['company_msi']),
            int(data['company_other']),
            int(data['company_toshiba']),
            int(data['type_2in1']),
            int(data['type_gaming']),
            int(data['type_netbook']),
            int(data['type_notebook']),
            int(data['type_ultrabook']),
            int(data['type_workstation']),
            int(data['os_linux']),
            int(data['os_mac']),
            int(data['os_other']),
            int(data['os_windows']),
            int(data['cpu_amd']),
            int(data['cpu_i3']),
            int(data['cpu_i5']),
            int(data['cpu_i7']),
            int(data['cpu_other']),
            int(data['gpu_amd']),
            int(data['gpu_intel']),
            int(data['gpu_nvidia'])
        ]
        
        # Make prediction
        prediction = model.predict([features])[0]
        
        return jsonify({'price': round(prediction, 2)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
