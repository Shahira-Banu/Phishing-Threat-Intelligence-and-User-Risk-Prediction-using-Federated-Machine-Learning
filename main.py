from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer
from pydantic import BaseModel

from database import SessionLocal, engine
from models import Base, User, Notification
from security import verify_password
from auth import create_token, decode_token


# Initialize FastAPI
app = FastAPI(title="Federated Phishing Intelligence API")

# Create database tables
Base.metadata.create_all(bind=engine)

# Token security
security = HTTPBearer()


# -----------------------------
# Request Models
# -----------------------------

class LoginRequest(BaseModel):
    username: str
    password: str


# -----------------------------
# Root Endpoint
# -----------------------------

@app.get("/")
def root():
    return {"message": "Secure Phishing Detection Server Running"}


# -----------------------------
# LOGIN
# -----------------------------

@app.post("/login")
def login(data: LoginRequest):

    db = SessionLocal()

    user = db.query(User).filter(User.username == data.username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid username")

    if not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_token(str(user.id))

    return {
        "access_token": token,
        "role": user.role,
        "username": user.username
    }


# -----------------------------
# NOTIFICATION PREVIEW
# -----------------------------

@app.get("/notifications/{client_id}")
def get_notifications(client_id: str):

    db = SessionLocal()

    alerts = db.query(Notification).filter(
        Notification.client_id == client_id
    ).all()

    result = []

    for a in alerts:
        result.append({
            "id": a.id,
            "preview": a.message[:50] + "...",
            "risk": a.risk_level
        })

    return result


# -----------------------------
# FULL ALERT ACCESS
# -----------------------------

@app.get("/notification/{alert_id}")
def get_alert(alert_id: int, token=Depends(security)):

    user_id = decode_token(token.credentials)

    db = SessionLocal()

    alert = db.query(Notification).filter(
        Notification.id == alert_id
    ).first()

    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    return {
        "message": alert.message,
        "risk": alert.risk_level,
        "modality": alert.modality
    }


# -----------------------------
# ADMIN MONITORING
# -----------------------------

@app.get("/admin/alerts")
def admin_alerts(token=Depends(security)):

    user_id = decode_token(token.credentials)

    db = SessionLocal()

    alerts = db.query(Notification).all()

    result = []

    for a in alerts:
        result.append({
            "client": a.client_id,
            "risk": a.risk_level,
            "message": a.message
        })

    return result