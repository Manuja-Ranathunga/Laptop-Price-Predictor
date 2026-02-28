# Laptop Price Predictor Web App

A simple Flask web application for predicting laptop prices using a pre-trained machine learning model.

## Features

- Modern, responsive UI with gradient design
- Real-time price predictions
- Input fields for all laptop specifications:
  - RAM and Weight (numeric)
  - Display features (Touchscreen, IPS)
  - Company, Type, OS, CPU, GPU (categorical)

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd website
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the Flask application:

   ```bash
   python app.py
   ```

2. Open your browser and navigate to:

   ```
   http://localhost:5000
   ```

3. Fill in the laptop specifications and click "Predict Price"

## Project Structure

```
.
├── app.py                 # Flask application and model loading
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
└── static/
    └── style.css         # Styling
```

## Model

- **Model File**: `model/predictor.pickle`
- **Features**: 31 (numeric + one-hot encoded categorical)
- **Output**: Predicted laptop price
