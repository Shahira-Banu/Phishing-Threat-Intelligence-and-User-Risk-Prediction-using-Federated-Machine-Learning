import os
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split

MODEL_FOLDER = "global_models"

DATASETS = {
    "email": "../client_1/email_dataset.csv",
    "qr": "../client_2/qr_dataset.csv",
    "sms": "../client_1/sms_dataset.csv",
    "url": "../client_2/url_dataset.csv",
    "voice": "../client_3/voice_dataset.csv"
}

MODELS = {
    "email": "global_email.pkl",
    "qr": "global_qr.pkl",
    "sms": "global_sms.pkl",
    "url": "global_url.pkl",
    "voice": "global_voice.pkl"
}

print("\n========= FEDERATED GLOBAL MODEL EVALUATION =========")

for modality in MODELS:

    print(f"\n========== {modality.upper()} MODEL ==========")

    model_path = os.path.join(MODEL_FOLDER, MODELS[modality])
    dataset_path = DATASETS[modality]

    if not os.path.exists(model_path):
        print("Model not found.")
        continue

    if not os.path.exists(dataset_path):
        print("Dataset not found:", dataset_path)
        continue

    model = joblib.load(model_path)

    df = pd.read_csv(dataset_path)

    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    y_pred = model.predict(X_test)

    print("Accuracy  :", round(accuracy_score(y_test, y_pred), 4))
    print("Precision :", round(precision_score(y_test, y_pred, average='weighted', zero_division=0), 4))
    print("Recall    :", round(recall_score(y_test, y_pred, average='weighted', zero_division=0), 4))
    print("F1-Score  :", round(f1_score(y_test, y_pred, average='weighted', zero_division=0), 4))

print("\nEvaluation Completed Successfully.")