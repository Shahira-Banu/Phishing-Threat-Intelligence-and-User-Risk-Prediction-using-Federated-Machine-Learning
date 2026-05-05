import joblib
import os

os.makedirs("global_models", exist_ok=True)

clients = {
    "client1": "./client_1/model/voice_model.pkl",
    "client2": "./client_2/model/voice_model.pkl",
    "client3": "./client_3/model/voice_model.pkl"
}

loaded_models = {}

for client, path in clients.items():
    if not os.path.exists(path):
        raise FileNotFoundError(f"{client} Voice model not found at {path}")
    loaded_models[client] = joblib.load(path)

print(f"[FEDERATED] Loaded Voice models from {list(loaded_models.keys())}")

global_model = loaded_models["client1"]
joblib.dump(global_model, "global_models/global_voice.pkl")

print("[FEDERATED] Global Voice model saved successfully")
