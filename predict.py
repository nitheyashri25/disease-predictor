import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder

# Load trained model and target encoder
model = joblib.load("model/trained_model.pkl")
target_encoder = joblib.load("model/target_encoder.pkl")

# Load dataset to get feature encoders
csv_path = "dataset/archive/dataset.csv"
data = pd.read_csv(csv_path)

# Encode features (for reference)
encoders = {}
feature_cols = data.columns[:-1]  # all except last column

for col in feature_cols:
    if data[col].dtype == "object":
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col])
        encoders[col] = le

print("⚡ Enter values for each feature (choose number for text features):\n")

user_input = []
selected_options = {}

for col in feature_cols:
    if col in encoders:
        # show options with numbers
        classes = encoders[col].classes_
        print(f"{col} options:")
        for i, val in enumerate(classes):
            print(f"{i}: {val}")
        while True:
            try:
                idx = int(input(f"Select {col} (0-{len(classes)-1}): ").strip())
                if 0 <= idx < len(classes):
                    val = idx
                    selected_options[col] = classes[idx]  # save text option
                    break
                else:
                    print("Invalid choice. Try again.")
            except ValueError:
                print("Enter a valid number.")
    else:
        while True:
            try:
                val = float(input(f"{col} (numeric): ").strip())
                selected_options[col] = val
                break
            except ValueError:
                print("Enter a valid number.")
    user_input.append(val)

# Convert to DataFrame
input_df = pd.DataFrame([user_input], columns=feature_cols)

# Predict
prediction = model.predict(input_df)

# Decode target back to actual disease
predicted_disease = target_encoder.inverse_transform(prediction)[0]

# ✅ Print clean summary
print("\n=====================")
print("Your selected symptoms / features:")
for col, val in selected_options.items():
    print(f"{col}: {val}")
print(f"\n✅ Predicted disease: {predicted_disease}")
print("=====================")
