"""
FHIR R4 Compliant API Endpoints
Provides HL7 FHIR standard endpoints for interoperability.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
import uuid

from app.db.session import get_db
from app.db.models import Patient, Anthropometric, Physiological, AnalysisResult
from medical_terminologies.fhir.resources import (
    FHIRPatient, FHIRObservation, FHIRCondition,
    FHIRMedicationRequest, FHIRDiagnosticReport,
    FHIRMapper
)
from medical_terminologies.mappings.loinc import LOINCMapper
from medical_terminologies.mappings.snomed_ct import SNOMEDMapper
from medical_terminologies.mappings.icd_codes import ICDMapper
from medical_terminologies.mappings.rxnorm import RxNormMapper

router = APIRouter()

# Initialize mappers
loinc_mapper = LOINCMapper()
snomed_mapper = SNOMEDMapper()
icd_mapper = ICDMapper()
rxnorm_mapper = RxNormMapper()
fhir_mapper = FHIRMapper()


@router.get("/Patient/{patient_id}", response_model=FHIRPatient)
async def get_fhir_patient(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get patient in FHIR format.

    Implements FHIR R4 Patient resource.
    """
    # Get patient
    result = await db.execute(
        select(Patient).where(Patient.id == patient_id)
    )
    patient = result.scalar_one_or_none()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Get anthropometric data for age/sex
    result = await db.execute(
        select(Anthropometric).where(Anthropometric.patient_id == patient_id)
    )
    anthropometric = result.scalar_one_or_none()

    if not anthropometric:
        raise HTTPException(status_code=404, detail="Patient anthropometric data not found")

    # Create FHIR Patient
    fhir_patient = fhir_mapper.create_patient(
        patient_id=str(patient.id),
        external_id=patient.external_id,
        age=anthropometric.age,
        sex=anthropometric.sex
    )

    return fhir_patient


@router.get("/Observation", response_model=List[FHIRObservation])
async def get_fhir_observations(
    patient_id: int,
    category: str = "vital-signs",
    db: AsyncSession = Depends(get_db)
):
    """
    Get observations in FHIR format.

    Implements FHIR R4 Observation resource.
    Query parameters:
    - patient_id: Patient identifier
    - category: vital-signs, laboratory, etc.
    """
    # Get physiological data
    result = await db.execute(
        select(Physiological).where(Physiological.patient_id == patient_id)
    )
    physiological = result.scalar_one_or_none()

    if not physiological:
        raise HTTPException(status_code=404, detail="Patient physiological data not found")

    observations = []

    # Map vital signs to FHIR Observations
    vital_signs = {
        "heart_rate": (physiological.heart_rate, "bpm", "/min"),
        "bp_systolic": (physiological.bp_systolic, "mmHg", "mm[Hg]"),
        "bp_diastolic": (physiological.bp_diastolic, "mmHg", "mm[Hg]"),
        "map": (physiological.map, "mmHg", "mm[Hg]"),
        "respiratory_rate": (physiological.respiratory_rate, "breaths/min", "/min"),
        "spo2": (physiological.spo2, "%", "%"),
        "temperature": (physiological.temperature, "°C", "Cel"),
    }

    for vital_key, (value, unit, ucum_code) in vital_signs.items():
        loinc_code_obj = loinc_mapper.get_vital_sign_code(vital_key)
        if loinc_code_obj and value is not None:
            observation = fhir_mapper.create_vital_sign_observation(
                obs_id=f"{patient_id}-{vital_key}",
                patient_id=str(patient_id),
                loinc_code=loinc_code_obj.code,
                loinc_display=loinc_code_obj.long_common_name,
                value=value,
                unit=unit,
                ucum_code=ucum_code
            )
            observations.append(observation)

    # Add laboratory tests
    lab_tests = {
        "hemoglobin": (physiological.hemoglobin, "g/dL", "g/dL"),
        "glucose": (physiological.glucose, "mg/dL", "mg/dL"),
    }

    for lab_key, (value, unit, ucum_code) in lab_tests.items():
        loinc_code_obj = loinc_mapper.get_lab_code(lab_key)
        if loinc_code_obj and value is not None:
            observation = fhir_mapper.create_vital_sign_observation(
                obs_id=f"{patient_id}-{lab_key}",
                patient_id=str(patient_id),
                loinc_code=loinc_code_obj.code,
                loinc_display=loinc_code_obj.long_common_name,
                value=value,
                unit=unit,
                ucum_code=ucum_code
            )
            observations.append(observation)

    return observations


@router.get("/Condition", response_model=List[FHIRCondition])
async def get_fhir_conditions(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get conditions (diagnoses/injuries) in FHIR format.

    Implements FHIR R4 Condition resource.
    """
    # Get latest analysis result for patient
    result = await db.execute(
        select(AnalysisResult)
        .join(AnalysisResult.trauma_scenario)
        .where(AnalysisResult.trauma_scenario.has(patient_id=patient_id))
        .order_by(AnalysisResult.created_at.desc())
        .limit(1)
    )
    analysis = result.scalar_one_or_none()

    if not analysis or not analysis.injuries:
        return []

    conditions = []

    for idx, injury in enumerate(analysis.injuries):
        # Map to SNOMED CT
        snomed_concept = snomed_mapper.map_injury_to_snomed(
            injury.get("injury_type", ""),
            injury.get("body_region", "")
        )

        # Map to ICD-10
        icd_code = icd_mapper.map_injury(
            injury.get("injury_type", ""),
            injury.get("body_region", "")
        )

        condition = fhir_mapper.create_injury_condition(
            condition_id=f"{patient_id}-condition-{idx}",
            patient_id=str(patient_id),
            injury_type=injury.get("injury_type", "Unknown"),
            body_region=injury.get("body_region", "Unknown"),
            snomed_code=snomed_concept.concept_id if snomed_concept else "404684003",
            snomed_display=snomed_concept.preferred_term if snomed_concept else "Clinical finding",
            icd10_code=icd_code.code if icd_code else "S00.0",
            icd10_display=icd_code.description if icd_code else "Injury",
            ais_severity=injury.get("ais_severity", 1)
        )
        conditions.append(condition)

    return conditions


@router.get("/MedicationRequest", response_model=List[FHIRMedicationRequest])
async def get_fhir_medication_requests(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get medication requests in FHIR format.

    Implements FHIR R4 MedicationRequest resource.
    """
    # Get latest analysis result for patient
    result = await db.execute(
        select(AnalysisResult)
        .join(AnalysisResult.trauma_scenario)
        .where(AnalysisResult.trauma_scenario.has(patient_id=patient_id))
        .order_by(AnalysisResult.created_at.desc())
        .limit(1)
    )
    analysis = result.scalar_one_or_none()

    if not analysis or not analysis.treatment_recommendations:
        return []

    medication_requests = []

    for idx, treatment in enumerate(analysis.treatment_recommendations):
        recommendation = treatment.get("recommendation", "")

        # Try to extract medication name
        # This is simplified - in production, use NLP or structured data
        medication_name = None
        for med_name in rxnorm_mapper.get_all_medications().keys():
            if med_name.lower() in recommendation.lower():
                medication_name = med_name
                break

        if medication_name:
            rxnorm_concept = rxnorm_mapper.get_medication(medication_name)
            if rxnorm_concept:
                med_request = fhir_mapper.create_medication_request(
                    med_id=f"{patient_id}-med-{idx}",
                    patient_id=str(patient_id),
                    rxnorm_code=rxnorm_concept.rxcui,
                    medication_name=rxnorm_concept.name,
                    indication=treatment.get("rationale", ""),
                    priority=treatment.get("priority", "ROUTINE"),
                    dosage=recommendation
                )
                medication_requests.append(med_request)

    return medication_requests


@router.get("/DiagnosticReport/{analysis_id}", response_model=FHIRDiagnosticReport)
async def get_fhir_diagnostic_report(
    analysis_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get diagnostic report in FHIR format.

    Implements FHIR R4 DiagnosticReport resource.
    """
    result = await db.execute(
        select(AnalysisResult).where(AnalysisResult.id == analysis_id)
    )
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    # Get patient ID
    result = await db.execute(
        select(AnalysisResult.trauma_scenario)
        .where(AnalysisResult.id == analysis_id)
    )
    scenario = result.scalar_one_or_none()
    patient_id = scenario.patient_id if scenario else 0

    # Build conclusion
    conclusion = f"Trauma analysis completed. ISS Score: {analysis.iss_score}. "
    conclusion += f"Survival probability: {analysis.survival_probability*100:.1f}%. "
    conclusion += f"Total injuries identified: {len(analysis.injuries) if analysis.injuries else 0}."

    diagnostic_report = fhir_mapper.create_diagnostic_report(
        report_id=str(analysis.id),
        patient_id=str(patient_id),
        iss_score=analysis.iss_score,
        survival_probability=analysis.survival_probability,
        conclusion=conclusion
    )

    return diagnostic_report


@router.get("/metadata")
async def get_capability_statement():
    """
    FHIR Capability Statement (metadata endpoint).

    Required by FHIR specification to describe server capabilities.
    """
    return {
        "resourceType": "CapabilityStatement",
        "status": "active",
        "date": "2026-01-18",
        "kind": "instance",
        "software": {
            "name": "Trauma Digital Twin",
            "version": "1.0.0"
        },
        "implementation": {
            "description": "FHIR R4 API for Trauma Digital Twin",
            "url": "/api/v1/fhir"
        },
        "fhirVersion": "4.0.1",
        "format": ["json"],
        "rest": [
            {
                "mode": "server",
                "resource": [
                    {
                        "type": "Patient",
                        "interaction": [{"code": "read"}, {"code": "search-type"}]
                    },
                    {
                        "type": "Observation",
                        "interaction": [{"code": "read"}, {"code": "search-type"}]
                    },
                    {
                        "type": "Condition",
                        "interaction": [{"code": "read"}, {"code": "search-type"}]
                    },
                    {
                        "type": "MedicationRequest",
                        "interaction": [{"code": "read"}, {"code": "search-type"}]
                    },
                    {
                        "type": "DiagnosticReport",
                        "interaction": [{"code": "read"}]
                    }
                ]
            }
        ]
    }
