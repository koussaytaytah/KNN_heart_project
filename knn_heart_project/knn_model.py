import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import joblib
import json

def load_data():
    # Load dataset
    data = pd.read_csv("dataset/heart.csv")

    # Drop 'id' and 'dataset' (not features)
    data = data.drop(['id', 'dataset'], axis=1)

    # Separate features and label
    X = data.drop("num", axis=1)
    y = data["num"]

    # Convert categorical columns to numeric using get_dummies
    X = pd.get_dummies(X, drop_first=True)  # Avoid dummy variable trap

    return X, y

def train_knn(save_model_path="knn_heart_model.joblib", save_metrics_path="training_metrics.json"):
    X, y = load_data()

    # Split dataset (Training / Testing)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Feature scaling
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train KNN
    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)

    # Accuracy
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    # Save model
    joblib.dump((model, scaler), save_model_path)

    # Save metrics
    metrics = {"accuracy": accuracy}
    with open(save_metrics_path, "w") as f:
        json.dump(metrics, f)

    print(f"✅ Model trained and saved to {save_model_path}")
    print(f"✅ Accuracy: {accuracy*100:.2f}%")

    return model, scaler, accuracy

