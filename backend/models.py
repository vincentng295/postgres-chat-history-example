from sqlalchemy import Column, Integer, String
from .db import Base

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    message = Column(String)
