import joblib
import numpy as np

# Load client models
client1_model = joblib.load("client1_model.pkl")
client2_model = joblib.load("client2_model.pkl")

# Get weights
w1 = client1_model.coef_
w2 = client2_model.coef_

b1 = client1_model.intercept_
b2 = client2_model.intercept_

# Federated Averaging
global_weights = (w1 + w2) / 2
global_bias = (b1 + b2) / 2

# Update global model (use client1 structure)
client1_model.coef_ = global_weights
client1_model.intercept_ = global_bias

# Save global model
joblib.dump(client1_model, "global_federated_model.pkl")

print("Federated model created successfully")