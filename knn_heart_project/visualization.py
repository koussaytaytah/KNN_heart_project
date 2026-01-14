import matplotlib.pyplot as plt
import seaborn as sns
from knn_model import train_knn
import pandas as pd

if __name__ == "__main__":
    out = train_knn(save_model_path=None)
    cm = out["confusion_matrix"]
    plt.figure(figsize=(6,5))
    sns.heatmap(cm, annot=True, fmt='d')
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.savefig("confusion_matrix.png")
    print("Saved confusion_matrix.png")
