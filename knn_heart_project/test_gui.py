import tkinter as tk
import numpy as np
import pandas as pd
from knn_model import train_knn, load_data
import joblib

# Load trained model and scaler
try:
    model, scaler = joblib.load("knn_heart_model.joblib")
except:
    model, scaler, _ = train_knn()
    model, scaler = joblib.load("knn_heart_model.joblib")

# List of categorical mappings
sex_map = {"Male": 1, "Female": 0}
thalch_map = {"Normal": 0, "Fixed": 1, "Reversible": 2}  # adjust based on your dataset
cp_map = {"typical":0, "atypical":1, "non-anginal":2, "asymptomatic":3}  # adjust if needed

def predict():
    try:
        # Get all values from entries
        data = {
            "age": float(e_age.get()),
            "sex": sex_map.get(e_sex.get(), 0),
            "cp": cp_map.get(e_cp.get(), 0),
            "trestbps": float(e_trestbps.get()),
            "chol": float(e_chol.get()),
            "fbs": float(e_fbs.get()),
            "restecg": float(e_restecg.get()),
            "thalch": float(e_thalch.get()),
            "exang": float(e_exang.get()),
            "oldpeak": float(e_oldpeak.get()),
            "slope": float(e_slope.get()),
            "ca": float(e_ca.get()),
            "thal": thalch_map.get(e_thal.get(), 0)
        }

        # Convert to DataFrame
        df = pd.DataFrame([data])
        df = pd.get_dummies(df)
        
        # Align columns with training data
        X_train, _ = load_data()
        df = df.reindex(columns=X_train.columns, fill_value=0)

        # Scale
        input_scaled = scaler.transform(df)
        result = model.predict(input_scaled)

        if result[0] == 0:
            lbl_result.config(text="🟢 No Heart Disease")
        else:
            lbl_result.config(text="🔴 Heart Disease Detected")
    except Exception as e:
        lbl_result.config(text=f"❌ Error: {e}")

# GUI window
app = tk.Tk()
app.title("Heart Disease Prediction - KNN")
app.geometry("400x700")

labels = [
    "Age", "Sex (Male/Female)", "Chest Pain (typical/atypical/non-anginal/asymptomatic)", 
    "Blood Pressure", "Cholesterol", "Fasting Blood Sugar (0/1)", "ECG (0/1/2)", 
    "Max Heart Rate", "Exercise Angina (0/1)", "Oldpeak", "Slope", "Major Vessels", "Thal (Normal/Fixed/Reversible)"
]

entries = []

for label in labels:
    tk.Label(app, text=label).pack()
    entry = tk.Entry(app)
    entry.pack()
    entries.append(entry)

(
    e_age, e_sex, e_cp, e_trestbps, e_chol, e_fbs,
    e_restecg, e_thalch, e_exang, e_oldpeak,
    e_slope, e_ca, e_thal
) = entries

tk.Button(app, text="Predict", command=predict).pack(pady=20)
lbl_result = tk.Label(app, text="", font=("Arial", 14))
lbl_result.pack()

app.mainloop()
