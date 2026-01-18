"""Trauma scenario and analysis database models."""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base


class TraumaScenario(Base):
    """Trauma scenario model."""
    __tablename__ = "trauma_scenarios"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Scenario description
    scenario_type = Column(String, nullable=False)  # e.g., "Vehicle Collision", "Fall", "Blunt Trauma"
    description = Column(Text)

    # Relationships
    patient = relationship("Patient", back_populates="trauma_scenarios")
    impact_parameters = relationship("ImpactParameters", back_populates="trauma_scenario", uselist=False)
    complications = relationship("Complications", back_populates="trauma_scenario", uselist=False)
    analysis_result = relationship("AnalysisResult", back_populates="trauma_scenario", uselist=False)


class ImpactParameters(Base):
    """Impact parameters (10 parameters)."""
    __tablename__ = "impact_parameters"

    id = Column(Integer, primary_key=True, index=True)
    trauma_scenario_id = Column(Integer, ForeignKey("trauma_scenarios.id"), unique=True, nullable=False)

    # Impact mechanics
    force = Column(Float, nullable=False)  # N
    direction = Column(String, nullable=False)  # e.g., "frontal", "lateral", "posterior"
    application_point = Column(String, nullable=False)  # e.g., "chest", "head", "abdomen"
    object_mass = Column(Float, nullable=False)  # kg
    velocity = Column(Float, nullable=False)  # m/s
    collision_angle = Column(Float, nullable=False)  # degrees
    contact_area = Column(Float, nullable=False)  # cm²
    surface_type = Column(String, nullable=False)  # e.g., "hard", "soft", "sharp"
    friction_coefficient = Column(Float)
    impact_energy = Column(Float)  # Joules (calculated)

    # Relationship
    trauma_scenario = relationship("TraumaScenario", back_populates="impact_parameters")


class Complications(Base):
    """Complication factors and medications (10 parameters)."""
    __tablename__ = "complications"

    id = Column(Integer, primary_key=True, index=True)
    trauma_scenario_id = Column(Integer, ForeignKey("trauma_scenarios.id"), unique=True, nullable=False)

    # Clinical factors
    pain_level = Column(Integer, nullable=False)  # 0-10 scale
    shock_risk = Column(Float)  # probability 0-1
    bleeding_probability = Column(Float)  # probability 0-1
    organ_compression_risk = Column(Float)  # probability 0-1
    cardiac_arrest_risk = Column(Float)  # probability 0-1
    respiratory_failure_risk = Column(Float)  # probability 0-1

    # Medication concentrations (mg/dL or appropriate units)
    anesthetic_concentration = Column(Float, default=0.0)
    opioid_concentration = Column(Float, default=0.0)
    anticoagulant_concentration = Column(Float, default=0.0)
    antibiotic_concentration = Column(Float, default=0.0)

    # Relationship
    trauma_scenario = relationship("TraumaScenario", back_populates="complications")


class AnalysisResult(Base):
    """Analysis results model."""
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    trauma_scenario_id = Column(Integer, ForeignKey("trauma_scenarios.id"), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Overall scores
    iss_score = Column(Integer)  # Injury Severity Score
    survival_probability = Column(Float)  # 0-1

    # Structured results (stored as JSON)
    injuries = Column(JSON)  # List of injury predictions
    physiology_timeline = Column(JSON)  # Time series of vital signs
    complication_risks = Column(JSON)  # List of complication risks
    treatment_recommendations = Column(JSON)  # Prioritized treatment list

    # Raw LLM response
    llm_response = Column(Text)

    # Relationship
    trauma_scenario = relationship("TraumaScenario", back_populates="analysis_result")
