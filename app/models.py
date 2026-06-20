from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class LogReport(Base):
    """
    Database model to store log processing analytics reports.
    """
    __tablename__ = "log_reports"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True, nullable=False)
    total_logs = Column(Integer, default=0)
    error_count = Column(Integer, default=0)
    error_rate_percentage = Column(Float, default=0.0)
    critical_anomalies = Column(JSON, nullable=True) # Stores list of suspicious IPs
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
