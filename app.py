from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# Load saved files
model = joblib.load("rf_model.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    df = pd.DataFrame([data])
    df = pd.get_dummies(df)
    df = df.reindex(columns=columns, fill_value=0)

    df_scaled = scaler.transform(df)

    # Prediction
    prediction = model.predict(df_scaled)[0]

    # Confidence
    prob = model.predict_proba(df_scaled)[0][1]

    # Attack type (basic logic)
    attack_type = "Normal"
    if prediction == 1:
        attack_type = "Attack"

    return jsonify({
        "prediction": int(prediction),
        "confidence": float(prob),
        "attack_type": attack_type
    })

if __name__ == "__main__":
    app.run(debug=True)