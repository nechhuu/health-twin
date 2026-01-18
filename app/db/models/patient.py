"""Patient and measurement database models."""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base


class Patient(Base):
    """Patient model."""
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    anthropometric = relationship("Anthropometric", back_populates="patient", uselist=False)
    physiological = relationship("Physiological", back_populates="patient", uselist=False)
    anatomical = relationship("Anatomical", back_populates="patient", uselist=False)
    trauma_scenarios = relationship("TraumaScenario", back_populates="patient")


class Anthropometric(Base):
    """Anthropometric measurements (10 parameters)."""
    __tablename__ = "anthropometric"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True, nullable=False)

    # Measurements
    age = Column(Integer, nullable=False)  # years
    sex = Column(String, nullable=False)  # "male" or "female"
    height = Column(Float, nullable=False)  # cm
    weight = Column(Float, nullable=False)  # kg
    bmi = Column(Float)  # kg/m²
    limb_length = Column(Float)  # cm
    chest_circumference = Column(Float)  # cm
    abdominal_circumference = Column(Float)  # cm
    lung_volume = Column(Float)  # L
    bone_density = Column(Float)  # g/cm²

    # Relationship
    patient = relationship("Patient", back_populates="anthropometric")


class Physiological(Base):
    """Physiological measurements (10 parameters)."""
    __tablename__ = "physiological"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True, nullable=False)

    # Vital signs
    heart_rate = Column(Integer, nullable=False)  # bpm
    bp_systolic = Column(Integer, nullable=False)  # mmHg
    bp_diastolic = Column(Integer, nullable=False)  # mmHg
    map = Column(Float)  # Mean Arterial Pressure, mmHg
    respiratory_rate = Column(Integer, nullable=False)  # breaths/min
    spo2 = Column(Float, nullable=False)  # %

    # Lab values
    temperature = Column(Float, nullable=False)  # °C
    blood_ph = Column(Float, nullable=False)
    hemoglobin = Column(Float, nullable=False)  # g/dL
    glucose = Column(Float, nullable=False)  # mg/dL

    # Relationship
    patient = relationship("Patient", back_populates="physiological")


class Anatomical(Base):
    """Anatomical measurements (10 parameters)."""
    __tablename__ = "anatomical"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True, nullable=False)

    # Organ sizes (cm or cm³)
    liver_size = Column(Float, nullable=False)
    spleen_size = Column(Float, nullable=False)
    kidney_size = Column(Float, nullable=False)
    heart_size = Column(Float, nullable=False)
    lung_size = Column(Float, nullable=False)

    # Structural measurements
    bone_thickness = Column(Float, nullable=False)  # mm
    muscle_mass = Column(Float, nullable=False)  # kg
    joint_strength = Column(Float, nullable=False)  # arbitrary units
    brain_volume = Column(Float, nullable=False)  # cm³
    skull_thickness = Column(Float, nullable=False)  # mm

    # Relationship
    patient = relationship("Patient", back_populates="anatomical")
