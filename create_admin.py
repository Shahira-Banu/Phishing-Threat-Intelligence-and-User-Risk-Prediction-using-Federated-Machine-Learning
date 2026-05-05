from database import SessionLocal, engine
from models import Base, User
from security import hash_password

# Create tables first
Base.metadata.create_all(bind=engine)

db = SessionLocal()

admin = User(
    username="admin",
    password_hash=hash_password("admin123"),
    role="ADMIN",
    client_id="ALL"
)

db.add(admin)
db.commit()

print("Admin user created successfully")