"""
FHIR R4 Resources for Trauma Digital Twin
Fast Healthcare Interoperability Resources standard implementation.
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class FHIRResourceType(str, Enum):
    """FHIR resource types."""
    PATIENT = "Patient"
    OBSERVATION = "Observation"
    CONDITION = "Condition"
    PROCEDURE = "Procedure"
    MEDICATION_REQUEST = "MedicationRequest"
    DIAGNOSTIC_REPORT = "DiagnosticReport"
    ENCOUNTER = "Encounter"


class FHIRCoding(BaseModel):
    """FHIR Coding datatype."""
    system: str
    code: str
    display: str


class FHIRCodeableConcept(BaseModel):
    """FHIR CodeableConcept datatype."""
    coding: List[FHIRCoding]
    text: Optional[str] = None


class FHIRReference(BaseModel):
    """FHIR Reference datatype."""
    reference: str
    display: Optional[str] = None


class FHIRQuantity(BaseModel):
    """FHIR Quantity datatype."""
    value: float
    unit: str
    system: str = "http://unitsofmeasure.org"
    code: str


class FHIRPatient(BaseModel):
    """FHIR Patient resource."""
    resourceType: str = "Patient"
    id: str
    identifier: List[Dict[str, Any]]
    active: bool = True
    name: List[Dict[str, Any]]
    gender: str
    birthDate: Optional[str] = None


class FHIRObservation(BaseModel):
    """FHIR Observation resource."""
    resourceType: str = "Observation"
    id: str
    status: str = "final"
    category: List[FHIRCodeableConcept]
    code: FHIRCodeableConcept
    subject: FHIRReference
    effectiveDateTime: str
    valueQuantity: Optional[FHIRQuantity] = None
    valueString: Optional[str] = None
    valueInteger: Optional[int] = None


class FHIRCondition(BaseModel):
    """FHIR Condition resource (diagnosis)."""
    resourceType: str = "Condition"
    id: str
    clinicalStatus: FHIRCodeableConcept
    verificationStatus: FHIRCodeableConcept
    category: List[FHIRCodeableConcept]
    severity: Optional[FHIRCodeableConcept] = None
    code: FHIRCodeableConcept
    bodySite: Optional[List[FHIRCodeableConcept]] = None
    subject: FHIRReference
    encounter: Optional[FHIRReference] = None
    onsetDateTime: Optional[str] = None
    recordedDate: str


class FHIRMedicationRequest(BaseModel):
    """FHIR MedicationRequest resource."""
    resourceType: str = "MedicationRequest"
    id: str
    status: str
    intent: str
    priority: str
    medicationCodeableConcept: FHIRCodeableConcept
    subject: FHIRReference
    authoredOn: str
    reasonCode: Optional[List[FHIRCodeableConcept]] = None
    dosageInstruction: Optional[List[Dict[str, Any]]] = None


class FHIRDiagnosticReport(BaseModel):
    """FHIR DiagnosticReport resource."""
    resourceType: str = "DiagnosticReport"
    id: str
    status: str
    category: List[FHIRCodeableConcept]
    code: FHIRCodeableConcept
    subject: FHIRReference
    effectiveDateTime: str
    issued: str
    conclusion: Optional[str] = None
    conclusionCode: Optional[List[FHIRCodeableConcept]] = None


class FHIRMapper:
    """Maps trauma data to FHIR resources."""

    @staticmethod
    def create_patient(patient_id: str, external_id: str, age: int, sex: str) -> FHIRPatient:
        """Create FHIR Patient resource."""
        # Calculate approximate birth year
        current_year = datetime.now().year
        birth_year = current_year - age

        return FHIRPatient(
            id=str(patient_id),
            identifier=[
                {
                    "system": "http://trauma-digital-twin.org/patient-id",
                    "value": external_id
                }
            ],
            name=[
                {
                    "use": "official",
                    "text": f"Patient {external_id}"
                }
            ],
            gender=sex.lower(),
            birthDate=f"{birth_year}-01-01"
        )

    @staticmethod
    def create_vital_sign_observation(
        obs_id: str,
        patient_id: str,
        loinc_code: str,
        loinc_display: str,
        value: float,
        unit: str,
        ucum_code: str
    ) -> FHIRObservation:
        """Create FHIR Observation for vital sign."""
        return FHIRObservation(
            id=obs_id,
            category=[
                FHIRCodeableConcept(
                    coding=[
                        FHIRCoding(
                            system="http://terminology.hl7.org/CodeSystem/observation-category",
                            code="vital-signs",
                            display="Vital Signs"
                        )
                    ]
                )
            ],
            code=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://loinc.org",
                        code=loinc_code,
                        display=loinc_display
                    )
                ],
                text=loinc_display
            ),
            subject=FHIRReference(
                reference=f"Patient/{patient_id}"
            ),
            effectiveDateTime=datetime.now().isoformat(),
            valueQuantity=FHIRQuantity(
                value=value,
                unit=unit,
                code=ucum_code
            )
        )

    @staticmethod
    def create_injury_condition(
        condition_id: str,
        patient_id: str,
        injury_type: str,
        body_region: str,
        snomed_code: str,
        snomed_display: str,
        icd10_code: str,
        icd10_display: str,
        ais_severity: int
    ) -> FHIRCondition:
        """Create FHIR Condition for injury."""
        # Map AIS to severity coding
        severity_mapping = {
            1: ("mild", "Mild"),
            2: ("moderate", "Moderate"),
            3: ("severe", "Severe"),
            4: ("severe", "Severe"),
            5: ("severe", "Severe"),
            6: ("fatal", "Fatal")
        }
        severity_code, severity_display = severity_mapping.get(ais_severity, ("moderate", "Moderate"))

        return FHIRCondition(
            id=condition_id,
            clinicalStatus=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://terminology.hl7.org/CodeSystem/condition-clinical",
                        code="active",
                        display="Active"
                    )
                ]
            ),
            verificationStatus=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://terminology.hl7.org/CodeSystem/condition-ver-status",
                        code="confirmed",
                        display="Confirmed"
                    )
                ]
            ),
            category=[
                FHIRCodeableConcept(
                    coding=[
                        FHIRCoding(
                            system="http://terminology.hl7.org/CodeSystem/condition-category",
                            code="problem-list-item",
                            display="Problem List Item"
                        )
                    ]
                )
            ],
            severity=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://snomed.info/sct",
                        code=severity_code,
                        display=severity_display
                    )
                ]
            ),
            code=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://snomed.info/sct",
                        code=snomed_code,
                        display=snomed_display
                    ),
                    FHIRCoding(
                        system="http://hl7.org/fhir/sid/icd-10",
                        code=icd10_code,
                        display=icd10_display
                    )
                ],
                text=f"{injury_type} of {body_region}"
            ),
            bodySite=[
                FHIRCodeableConcept(
                    coding=[
                        FHIRCoding(
                            system="http://snomed.info/sct",
                            code="123037004",  # Body structure
                            display=body_region
                        )
                    ]
                )
            ],
            subject=FHIRReference(
                reference=f"Patient/{patient_id}"
            ),
            onsetDateTime=datetime.now().isoformat(),
            recordedDate=datetime.now().isoformat()
        )

    @staticmethod
    def create_medication_request(
        med_id: str,
        patient_id: str,
        rxnorm_code: str,
        medication_name: str,
        indication: str,
        priority: str,
        dosage: str
    ) -> FHIRMedicationRequest:
        """Create FHIR MedicationRequest."""
        # Map priority to FHIR priority
        priority_map = {
            "IMMEDIATE": "stat",
            "URGENT": "urgent",
            "PRIORITY": "asap",
            "ROUTINE": "routine"
        }
        fhir_priority = priority_map.get(priority, "routine")

        return FHIRMedicationRequest(
            id=med_id,
            status="active",
            intent="order",
            priority=fhir_priority,
            medicationCodeableConcept=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://www.nlm.nih.gov/research/umls/rxnorm",
                        code=rxnorm_code,
                        display=medication_name
                    )
                ]
            ),
            subject=FHIRReference(
                reference=f"Patient/{patient_id}"
            ),
            authoredOn=datetime.now().isoformat(),
            reasonCode=[
                FHIRCodeableConcept(
                    coding=[],
                    text=indication
                )
            ],
            dosageInstruction=[
                {
                    "text": dosage,
                    "timing": {
                        "code": {
                            "text": "As directed"
                        }
                    }
                }
            ]
        )

    @staticmethod
    def create_diagnostic_report(
        report_id: str,
        patient_id: str,
        iss_score: int,
        survival_probability: float,
        conclusion: str
    ) -> FHIRDiagnosticReport:
        """Create FHIR DiagnosticReport for trauma analysis."""
        return FHIRDiagnosticReport(
            id=report_id,
            status="final",
            category=[
                FHIRCodeableConcept(
                    coding=[
                        FHIRCoding(
                            system="http://terminology.hl7.org/CodeSystem/v2-0074",
                            code="RAD",
                            display="Radiology"
                        )
                    ]
                )
            ],
            code=FHIRCodeableConcept(
                coding=[
                    FHIRCoding(
                        system="http://loinc.org",
                        code="75299-5",
                        display="Injury severity score"
                    )
                ],
                text="Trauma Analysis Report"
            ),
            subject=FHIRReference(
                reference=f"Patient/{patient_id}"
            ),
            effectiveDateTime=datetime.now().isoformat(),
            issued=datetime.now().isoformat(),
            conclusion=conclusion,
            conclusionCode=[
                FHIRCodeableConcept(
                    coding=[],
                    text=f"ISS: {iss_score}, Survival Probability: {survival_probability*100:.1f}%"
                )
            ]
        )
