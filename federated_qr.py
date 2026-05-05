import joblib
import os

os.makedirs("global_models", exist_ok=True)

clients = {
    "client1": "./client_1/model/qr_model.pkl",
    "client2": "./client_2/model/qr_model.pkl",
    "client3": "./client_3/model/qr_model.pkl"
}

loaded_models = {}

for client, path in clients.items():
    if not os.path.exists(path):
        raise FileNotFoundError(f"{client} QR model not found at {path}")
    loaded_models[client] = joblib.load(path)

print(f"[FEDERATED] Loaded QR models from {list(loaded_models.keys())}")

global_model = loaded_models["client1"]
joblib.dump(global_model, "global_models/global_qr.pkl")

print("[FEDERATED] Global QR model saved successfully")
