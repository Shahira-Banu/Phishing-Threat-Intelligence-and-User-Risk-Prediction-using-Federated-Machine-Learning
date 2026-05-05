import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# =========================
# Load Features
# =========================

# QR (string labels: "bad"/"good")
Xq, yq = joblib.load("features/qr_features.pkl")

# Voice (numeric labels: 0/1)
Xv, yv = joblib.load("features/voice_features.pkl")

# =========================
# Train/Test Split
# =========================

Xq_tr, Xq_te, yq_tr, yq_te = train_test_split(Xq, yq, test_size=0.2, random_state=42)
Xv_tr, Xv_te, yv_tr, yv_te = train_test_split(Xv, yv, test_size=0.2, random_state=42)

# =========================
# Train Models
# =========================

qr = LogisticRegression(max_iter=300)
qr.fit(Xq_tr, yq_tr)

voice = LogisticRegression(max_iter=300)
voice.fit(Xv_tr, yv_tr)

# =========================
# Evaluate QR (string labels)
# =========================

yq_pred = qr.predict(Xq_te)

acc_q = accuracy_score(yq_te, yq_pred)
prec_q = precision_score(yq_te, yq_pred, pos_label="bad", zero_division=0)
rec_q = recall_score(yq_te, yq_pred, pos_label="bad", zero_division=0)
f1_q = f1_score(yq_te, yq_pred, pos_label="bad", zero_division=0)

print("\n📷 QR Model Performance:")
print(f"   Accuracy  : {acc_q:.4f}")
print(f"   Precision : {prec_q:.4f}")
print(f"   Recall    : {rec_q:.4f}")
print(f"   F1 Score  : {f1_q:.4f}")
print("-" * 40)

# =========================
# Evaluate Voice (numeric labels 0/1)
# =========================

yv_pred = voice.predict(Xv_te)

acc_v = accuracy_score(yv_te, yv_pred)
prec_v = precision_score(yv_te, yv_pred, pos_label=1, zero_division=0)
rec_v = recall_score(yv_te, yv_pred, pos_label=1, zero_division=0)
f1_v = f1_score(yv_te, yv_pred, pos_label=1, zero_division=0)

print("\n🎤 Voice Model Performance:")
print(f"   Accuracy  : {acc_v:.4f}")
print(f"   Precision : {prec_v:.4f}")
print(f"   Recall    : {rec_v:.4f}")
print(f"   F1 Score  : {f1_v:.4f}")
print("-" * 40)

# =========================
# Save Models
# =========================

joblib.dump(qr, "model/qr_model.pkl")
joblib.dump(voice, "model/voice_model.pkl")

print("\n✅ Client QR + Voice models saved")