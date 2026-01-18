"""Pydantic schemas for analysis results."""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class InjuryPrediction(BaseModel):
    """Individual injury prediction."""
    body_region: str = Field(..., description="Affected body region")
    structure: str = Field(..., description="Specific anatomical structure")
    injury_type: str = Field(..., description="Type of injury")
    ais_severity: int = Field(..., ge=1, le=6, description="AIS severity score (1-6)")
    probability: float = Field(..., ge=0, le=1, description="Probability of injury (0-1)")
    description: str = Field(..., description="Detailed injury description")


class PhysiologyTimepoint(BaseModel):
    """Physiological values at a specific time."""
    time_minutes: int = Field(..., description="Time in minutes from trauma")
    heart_rate: int = Field(..., description="Heart rate in bpm")
    bp_systolic: int = Field(..., description="Systolic BP in mmHg")
    bp_diastolic: int = Field(..., description="Diastolic BP in mmHg")
    spo2: float = Field(..., description="Oxygen saturation (%)")
    hemoglobin: float = Field(..., description="Hemoglobin in g/dL")


class ComplicationRisk(BaseModel):
    """Complication risk prediction."""
    type: str = Field(..., description="Type of complication")
    probability: float = Field(..., ge=0, le=1, description="Probability (0-1)")
    onset_hours: Optional[float] = Field(None, description="Expected onset time in hours")
    severity: str = Field(..., description="Severity level (mild, moderate, severe)")


class TreatmentRecommendation(BaseModel):
    """Treatment recommendation."""
    priority: str = Field(..., description="Priority level (IMMEDIATE, URGENT, PRIORITY, ROUTINE)")
    category: str = Field(..., description="Treatment category (resuscitation, surgical, medical, etc.)")
    recommendation: str = Field(..., description="Specific treatment recommendation")
    rationale: str = Field(..., description="Clinical rationale")


class AnalysisResponse(BaseModel):
    """Complete analysis results."""
    id: int
    trauma_scenario_id: int
    created_at: datetime

    # Overall assessment
    iss_score: int = Field(..., description="Injury Severity Score")
    survival_probability: float = Field(..., ge=0, le=1, description="Survival probability (0-1)")

    # Detailed results
    injuries: List[InjuryPrediction]
    physiology_timeline: List[PhysiologyTimepoint]
    complication_risks: List[ComplicationRisk]
    treatment_recommendations: List[TreatmentRecommendation]

    class Config:
        from_attributes = True


class AnalysisRequest(BaseModel):
    """Request to run trauma analysis."""
    trauma_scenario_id: int = Field(..., description="Trauma scenario ID to analyze")


class CalculatedPhysics(BaseModel):
    """Calculated physics values."""
    impact_energy: float = Field(..., description="Impact energy in Joules")
    impact_pressure: float = Field(..., description="Impact pressure in MPa")
    momentum: float = Field(..., description="Momentum in kg·m/s")
