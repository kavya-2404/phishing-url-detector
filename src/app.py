# src/app.py
from flask import Flask, request, jsonify
import joblib
import pandas as pd
from feature_extraction import extract_features

app = Flask(__name__)

MODEL_PATH = "models/phish_model.pkl"
FEATURES_PATH = "models/features.txt"

# Load trained model
model = joblib.load(MODEL_PATH)
with open(FEATURES_PATH, "r") as f:
    feature_cols = [c.strip() for c in f.read().split(",") if c.strip()]


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(force=True)
    url = payload.get("url") if isinstance(payload, dict) else None
    if not url:
        return jsonify({"error": "Please provide JSON body with 'url' field."}), 400

    feats = extract_features(url)
    X = pd.DataFrame([feats])

    # Ensure all features exist in the correct order
    for col in feature_cols:
        if col not in X.columns:
            X[col] = -1
    X = X[feature_cols]

    proba = float(model.predict_proba(X)[0][1])
    pred = int(model.predict(X)[0])
    return jsonify({
        "url": url,
        "prediction": "phishing" if pred == 1 else "legitimate",
        "phishing_probability": proba
    })

if __name__ == "__main__":
    # Only bind to localhost to avoid firewall prompts
    app.run(debug=True, host="127.0.0.1", port=5000)
