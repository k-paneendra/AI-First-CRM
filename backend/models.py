from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
import datetime

class HCP(Base):
    __tablename__ = "hcps"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    specialty = Column(String(255))
    email = Column(String(255), unique=True, index=True)
    
    # Relationship to interactions
    interactions = relationship("Interaction", back_populates="hcp")

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id"))
    interaction_type = Column(String(100)) # e.g., Meeting, Email, Call
    date_time = Column(DateTime, default=datetime.datetime.utcnow)
    summary = Column(Text)
    sentiment = Column(String(50)) # e.g., Positive, Neutral, Negative
    follow_up_action = Column(Text)
    
    # Relationship to HCP
    hcp = relationship("HCP", back_populates="interactions")