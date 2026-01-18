"""Pydantic schemas for patient measurements."""
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


class AnthropometricCreate(BaseModel):
    """Anthropometric measurements schema (10 parameters)."""
    age: int = Field(..., ge=0, le=120, description="Age in years")
    sex: str = Field(..., description="Patient sex: male or female")
    height: float = Field(..., gt=0, le=300, description="Height in cm")
    weight: float = Field(..., gt=0, le=500, description="Weight in kg")
    bmi: Optional[float] = Field(None, ge=10, le=100, description="Body Mass Index (kg/m²)")
    limb_length: float = Field(..., gt=0, le=200, description="Limb length in cm")
    chest_circumference: float = Field(..., gt=0, le=300, description="Chest circumference in cm")
    abdominal_circumference: float = Field(..., gt=0, le=300, description="Abdominal circumference in cm")
    lung_volume: float = Field(..., gt=0, le=10, description="Lung volume in liters")
    bone_density: float = Field(..., gt=0, le=5, description="Bone density in g/cm²")

    @field_validator('sex')
    @classmethod
    def validate_sex(cls, v):
        if v.lower() not in ['male', 'female']:
            raise ValueError('Sex must be "male" or "female"')
        return v.lower()

    class Config:
        from_attributes = True


class PhysiologicalCreate(BaseModel):
    """Physiological measurements schema (10 parameters)."""
    heart_rate: int = Field(..., ge=20, le=300, description="Heart rate in bpm")
    bp_systolic: int = Field(..., ge=50, le=300, description="Systolic blood pressure in mmHg")
    bp_diastolic: int = Field(..., ge=30, le=200, description="Diastolic blood pressure in mmHg")
    map: Optional[float] = Field(None, ge=40, le=200, description="Mean Arterial Pressure in mmHg")
    respiratory_rate: int = Field(..., ge=5, le=60, description="Respiratory rate in breaths/min")
    spo2: float = Field(..., ge=50, le=100, description="Oxygen saturation (%)")
    temperature: float = Field(..., ge=30, le=45, description="Body temperature in °C")
    blood_ph: float = Field(..., ge=6.8, le=7.8, description="Blood pH")
    hemoglobin: float = Field(..., ge=5, le=25, description="Hemoglobin in g/dL")
    glucose: float = Field(..., ge=20, le=600, description="Blood glucose in mg/dL")

    class Config:
        from_attributes = True


class AnatomicalCreate(BaseModel):
    """Anatomical measurements schema (10 parameters)."""
    liver_size: float = Field(..., gt=0, le=30, description="Liver size in cm")
    spleen_size: float = Field(..., gt=0, le=20, description="Spleen size in cm")
    kidney_size: float = Field(..., gt=0, le=20, description="Kidney size in cm")
    heart_size: float = Field(..., gt=0, le=30, description="Heart size in cm")
    lung_size: float = Field(..., gt=0, le=50, description="Lung size in cm")
    bone_thickness: float = Field(..., gt=0, le=50, description="Bone thickness in mm")
    muscle_mass: float = Field(..., gt=0, le=100, description="Muscle mass in kg")
    joint_strength: float = Field(..., gt=0, le=100, description="Joint strength (arbitrary units)")
    brain_volume: float = Field(..., gt=0, le=2000, description="Brain volume in cm³")
    skull_thickness: float = Field(..., gt=0, le=30, description="Skull thickness in mm")

    class Config:
        from_attributes = True


class ImpactParametersCreate(BaseModel):
    """Impact parameters schema (10 parameters)."""
    force: float = Field(..., gt=0, description="Impact force in Newtons")
    direction: str = Field(..., description="Impact direction (frontal, lateral, posterior, etc.)")
    application_point: str = Field(..., description="Impact application point (head, chest, abdomen, etc.)")
    object_mass: float = Field(..., gt=0, description="Object mass in kg")
    velocity: float = Field(..., gt=0, description="Impact velocity in m/s")
    collision_angle: float = Field(..., ge=0, le=180, description="Collision angle in degrees")
    contact_area: float = Field(..., gt=0, description="Contact area in cm²")
    surface_type: str = Field(..., description="Surface type (hard, soft, sharp, etc.)")
    friction_coefficient: float = Field(0.5, ge=0, le=2, description="Friction coefficient")
    impact_energy: Optional[float] = Field(None, description="Impact energy in Joules (calculated)")

    class Config:
        from_attributes = True


class ComplicationsCreate(BaseModel):
    """Complications and medications schema (10 parameters)."""
    pain_level: int = Field(..., ge=0, le=10, description="Pain level on 0-10 scale")
    shock_risk: float = Field(0.0, ge=0, le=1, description="Shock risk probability (0-1)")
    bleeding_probability: float = Field(0.0, ge=0, le=1, description="Bleeding probability (0-1)")
    organ_compression_risk: float = Field(0.0, ge=0, le=1, description="Organ compression risk (0-1)")
    cardiac_arrest_risk: float = Field(0.0, ge=0, le=1, description="Cardiac arrest risk (0-1)")
    respiratory_failure_risk: float = Field(0.0, ge=0, le=1, description="Respiratory failure risk (0-1)")
    anesthetic_concentration: float = Field(0.0, ge=0, description="Anesthetic concentration (mg/dL)")
    opioid_concentration: float = Field(0.0, ge=0, description="Opioid concentration (mg/dL)")
    anticoagulant_concentration: float = Field(0.0, ge=0, description="Anticoagulant concentration (mg/dL)")
    antibiotic_concentration: float = Field(0.0, ge=0, description="Antibiotic concentration (mg/dL)")

    class Config:
        from_attributes = True


class PatientCreate(BaseModel):
    """Patient creation schema."""
    external_id: str = Field(..., description="External patient ID")


class PatientResponse(BaseModel):
    """Patient response schema."""
    id: int
    external_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TraumaScenarioCreate(BaseModel):
    """Trauma scenario creation schema."""
    patient_id: int = Field(..., description="Patient ID")
    scenario_type: str = Field(..., description="Type of trauma scenario")
    description: Optional[str] = Field(None, description="Detailed description of the scenario")


class TraumaScenarioResponse(BaseModel):
    """Trauma scenario response schema."""
    id: int
    patient_id: int
    scenario_type: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
