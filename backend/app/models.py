from datetime import datetime, date
from decimal import Decimal
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    Text,
)
from sqlalchemy.orm import relationship
from app.database import Base


class Upload(Base):
    """Registra cada archivo CSV que se sube al sistema."""
    __tablename__ = "uploads"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    total_rows = Column(Integer, default=0, nullable=False)
    inserted_rows = Column(Integer, default=0, nullable=False)
    duplicate_rows = Column(Integer, default=0, nullable=False)

    # Relación: un archivo subido tiene muchas transacciones
    transactions = relationship("Transaction", back_populates="upload")


class Transaction(Base):
    """Guarda cada gasto/movimiento individual leído del CSV."""
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    upload_id = Column(Integer, ForeignKey("uploads.id"), nullable=False)
    tx_date = Column(Date, nullable=False)
    description = Column(String(255), nullable=False)
    category = Column(String(100), nullable=True)
    # Numeric(12, 2): exacto para montos monetarios, nunca float
    amount = Column(Numeric(12, 2), nullable=False)
    # row_hash único: evita duplicados a nivel de base de datos
    row_hash = Column(String(64), unique=True, nullable=False, index=True)

    upload = relationship("Upload", back_populates="transactions")
    anomalies = relationship("Anomaly", back_populates="transaction")


class Anomaly(Base):
    """Registra alertas o gastos anómalos detectados sobre una transacción."""
    __tablename__ = "anomalies"

    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(Integer, ForeignKey("transactions.id"), nullable=False)
    reason = Column(Text, nullable=False)
    severity = Column(String(20), nullable=False, default="medium")
    detected_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    transaction = relationship("Transaction", back_populates="anomalies")