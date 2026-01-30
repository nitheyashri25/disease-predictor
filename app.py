from flask import Flask, render_template, request
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder

app = Flask(__name__)

# Load model and target encoder
model = joblib.load("model/trained_model.pkl")
target_encoder = joblib.load("model/target_encoder.pkl")

# Load dataset to get feature options
csv_path = "dataset/archive/dataset.csv"
data = pd.read_csv(csv_path)

# Encode features for reference
feature_cols = data.columns[:-1]
encoders = {}
feature_options = {}

for col in feature_cols:
    if data[col].dtype == "object":
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col])
        encoders[col] = le
        feature_options[col] = le.classes_.tolist()
    else:
        feature_options[col] = []  # numeric

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    selected_features = {}

    if request.method == "POST":
        user_input = []
        for col in feature_cols:
            if col in encoders:
                val = int(request.form[col])
                user_input.append(val)
                selected_features[col] = encoders[col].classes_[val]
            else:
                val = float(request.form[col])
                user_input.append(val)
                selected_features[col] = val

        input_df = pd.DataFrame([user_input], columns=feature_cols)
        pred = model.predict(input_df)
        prediction = target_encoder.inverse_transform(pred)[0]

    return render_template("index.html", feature_options=feature_options,
                           prediction=prediction, selected_features=selected_features)

if __name__ == "__main__":
    app.run(debug=True)
