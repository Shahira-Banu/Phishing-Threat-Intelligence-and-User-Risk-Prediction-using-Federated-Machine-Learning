from sqlalchemy import Column, Integer, String
from database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True, index=True)

    password_hash = Column(String)

    role = Column(String)

    client_id = Column(String)


class Notification(Base):

    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)

    client_id = Column(String)

    message = Column(String)

    risk_level = Column(String)

    modality = Column(String)