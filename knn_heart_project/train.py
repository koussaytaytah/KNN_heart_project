from knn_model import train_knn

# ✅ Train the model
model, scaler, accuracy = train_knn(save_model_path="knn_heart_model.joblib")

# ✅ Print results
print("✅ Model trained successfully!")
print(f"✅ Accuracy: {accuracy * 100:.2f}%")
