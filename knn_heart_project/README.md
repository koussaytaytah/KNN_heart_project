# KNN Heart Disease Prediction Project

## Overview
This project uses the K-Nearest Neighbors (KNN) algorithm to predict heart disease from the "Heart Disease UCI" dataset.

## Contents
- `dataset/heart.csv` - Put the Kaggle dataset CSV here (not included).
- `knn_model.py` - Training and utility functions.
- `train.py` - Script to train the model and save it.
- `test_gui.py` - Tkinter GUI to manually input patient data and get predictions.
- `visualization.py` - Script to create a confusion matrix image.
- `knn_heart_model.joblib` - Saved model (created after running train.py).
- `training_metrics.json` - Metrics saved from training.

## How to run
1. Put `heart.csv` (from Kaggle Heart Disease UCI) into the `dataset/` folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train:
   ```bash
   python train.py
   ```
4. Launch GUI (after training):
   ```bash
   python test_gui.py
   ```
5. Generate visualization:
   ```bash
   python visualization.py
   ```

## Notes
- The dataset file is not included. Download it from Kaggle (Heart Disease UCI) and place it under `dataset/heart.csv`.
