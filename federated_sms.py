import joblib
import os

os.makedirs("global_models", exist_ok=True)

# Use ONE reference SMS model (same logic as other modalities)
sms_model_path = "./client_1/model/sms_model.pkl"

if not os.path.exists(sms_model_path):
    raise FileNotFoundError("SMS model not found. Train SMS model first.")

model = joblib.load(sms_model_path)

joblib.dump(model, "global_models/global_sms.pkl")

print("[FEDERATED] Global SMS model saved successfully")
