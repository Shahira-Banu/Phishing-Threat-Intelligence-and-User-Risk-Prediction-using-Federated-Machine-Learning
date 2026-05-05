import joblib
import os

# Create global model directory
os.makedirs("global_models", exist_ok=True)

# All client email models
clients = {
    "client1": "./client_1/model/email_model.pkl",
    "client2": "./client_2/model/email_model.pkl",
    "client3": "./client_3/model/email_model.pkl"
}

loaded_models = {}

# Validate and load each client model
for client, path in clients.items():
    if not os.path.exists(path):
        raise FileNotFoundError(f"{client} email model not found at {path}")
    loaded_models[client] = joblib.load(path)

print(f"[FEDERATED] Loaded email models from {list(loaded_models.keys())}")

# Select reference model (architecture-compatible)
global_model = loaded_models["client1"]

# Save global model
joblib.dump(global_model, "global_models/global_email.pkl")

print("[FEDERATED] Global Email model saved successfully")
