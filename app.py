
import pickle
import pandas as pd

from pathlib import Path
from flask import Flask, render_template, request

# Load trained MLR model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "MLR_MODEL.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Create Flask application
app = Flask(__name__)

# Display home page
@app.route("/")
def home():
    return render_template("index.html")


# Receive input and predict house price
@app.route("/predict", methods=["POST"])
def prediction():

    try:
        features = {
            "bedrooms": float(request.form["bedrooms"]),
            "bathrooms": float(request.form["bathrooms"]),
            "sqft_living": float(request.form["sqft_living"]),
            "sqft_lot": float(request.form["sqft_lot"]),
            "floors": float(request.form["floors"]),
            "waterfront": float(request.form["waterfront"]),
            "view": float(request.form["view"]),
            "condition": float(request.form["condition"]),
            "sqft_above": float(request.form["sqft_above"]),
            "sqft_basement": float(request.form["sqft_basement"]),
            "yr_built": float(request.form["yr_built"]),
            "yr_renovated": float(request.form["yr_renovated"]),
            "city": float(request.form["city"])
        }

        # Arrange columns in the exact training order
        columns = [
            "bedrooms", "bathrooms", "sqft_living", "sqft_lot",
            "floors", "waterfront", "view", "condition",
            "sqft_above", "sqft_basement", "yr_built",
            "yr_renovated", "city"
        ]

        input_data = pd.DataFrame([features], columns=columns)

        # Predict house price
        result = model.predict(input_data)[0]

        prediction_text = f"{result:,.2f}"

        return render_template(
            "index.html",
            prediction_text=prediction_text
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="Please enter valid values in all fields."
        )


if __name__ == "__main__":
    app.run(debug=True)
