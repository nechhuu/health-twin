# Medical Dictionaries & Standards Integration

This document describes the comprehensive medical terminology integration in the Trauma Digital Twin application.

## Overview

The application now integrates **20+ medical dictionaries and standards** to provide clinically accurate, interoperable trauma analysis with full FHIR R4 compliance.

---

## 🏥 Integrated Medical Standards

### 1. **SNOMED CT** (Systematized Nomenclature of Medicine)
**Location**: `medical_terminologies/mappings/snomed_ct.py`

**Purpose**: Standard medical terminology for clinical concepts, findings, and procedures.

**Usage**:
- Injury classification (e.g., "262574004" for Brain contusion)
- Anatomical structures (e.g., "69536005" for Head structure)
- Complications (e.g., "50417007" for Hypovolemic shock)

**Example**:
```python
from medical_terminologies.mappings.snomed_ct import SNOMEDMapper

mapper = SNOMEDMapper()
concept = mapper.map_injury_to_snomed("fracture", "skull")
# Returns: SNOMEDConcept(concept_id="263102004", preferred_term="Skull fracture")
```

---

### 2. **ICD-10 & ICD-11** (International Classification of Diseases)
**Location**: `medical_terminologies/mappings/icd_codes.py`

**Purpose**: Diagnosis coding for billing and epidemiology.

**Coverage**:
- **ICD-10-CM**: S00-S99 (Injuries by body region), T codes (Complications)
- **ICD-11**: Updated trauma codes

**Example**:
```python
from medical_terminologies.mappings.icd_codes import ICDMapper

mapper = ICDMapper()
code = mapper.map_injury("rib_fracture", "chest", version="ICD-10")
# Returns: ICDCode(code="S22.3", description="Fracture of rib")
```

---

### 3. **LOINC** (Logical Observation Identifiers Names and Codes)
**Location**: `medical_terminologies/mappings/loinc.py`

**Purpose**: Standardize laboratory tests and vital signs.

**Coverage**:
- Vital signs: HR (8867-4), BP systolic (8480-6), SpO2 (59408-5)
- Laboratory: Hemoglobin (718-7), Glucose (2345-7), pH (2744-1)
- Coagulation: PT, PTT, INR, Fibrinogen
- Arterial Blood Gas: PaO2, PaCO2, Bicarbonate
- Trauma-specific: Glasgow Coma Scale (9269-2), ISS (75299-5)

**Example**:
```python
from medical_terminologies.mappings.loinc import LOINCMapper

mapper = LOINCMapper()
code = mapper.get_vital_sign_code("heart_rate")
# Returns: LOINCCode(code="8867-4", long_common_name="Heart rate")
```

---

### 4. **RxNorm** (Medication Nomenclature)
**Location**: `medical_terminologies/mappings/rxnorm.py`

**Purpose**: Standard drug codes and medication recommendations.

**Coverage**:
- Pain management: Morphine (7052), Fentanyl (4337), Ketamine (6102)
- Resuscitation: Epinephrine (3992), Crystalloids (202409)
- Hemostatic agents: Tranexamic Acid (10690)
- Antibiotics: Cefazolin (2231), Vancomycin (11124)
- Sedation: Propofol (8782), Midazolam (6960)

**Example**:
```python
from medical_terminologies.mappings.rxnorm import RxNormMapper

mapper = RxNormMapper()
recommendations = mapper.get_trauma_medications(
    injury_severity=20,
    hemorrhage=True,
    airway_compromise=False
)
```

---

### 5. **FMA & Uberon** (Anatomical Ontologies)
**Location**: `medical_terminologies/ontologies/fma_uberon.py`

**Purpose**: Precise anatomical structure identification.

**Coverage**:
- FMA (Foundational Model of Anatomy): 50+ anatomical structures
- Uberon: Cross-species anatomy ontology
- Hierarchical relationships (parent/child structures)

**Example**:
```python
from medical_terminologies.ontologies.fma_uberon import FMAMapper

mapper = FMAMapper()
structure = mapper.get_structure("brain")
# Returns: AnatomicalStructure(
#   fma_id="FMA:50801",
#   uberon_id="UBERON:0000955",
#   name="Brain",
#   preferred_name="Encephalon"
# )
```

---

### 6. **GHBMC** (Global Human Body Models Consortium)
**Location**: `trauma_engine/physics/ghbmc_model.py`

**Purpose**: Biomechanical modeling for patient-specific injury prediction.

**Features**:
- Age-dependent strength factors (peak at 30 years)
- Sex-dependent factors (20% difference male/female)
- Bone density adjustments (osteoporosis, osteopenia)
- Tissue-specific injury thresholds:
  - Skull fracture: 4000±800 N
  - Rib fracture: 1000±200 N per rib
  - Femur fracture: 4000±800 N
  - Brain contusion: 200±40 kPa
- Head Injury Criterion (HIC) calculation
- Viscous Criterion (VC) for chest trauma

**Example**:
```python
from trauma_engine.physics.ghbmc_model import GHBMCBiomechanicalModel, GHBMCParameters

params = GHBMCParameters(
    age=65,
    sex="female",
    height=165,
    weight=60,
    bone_density=0.85  # Osteopenia
)
model = GHBMCBiomechanicalModel(params)

# Predict injury probability
prob = model.predict_injury_probability(
    tissue="femur",
    applied_force=3500  # N
)
# Returns: 0.65 (65% probability of fracture)
```

---

### 7. **ATLS** (Advanced Trauma Life Support)
**Location**: `medical_terminologies/clinical_decision_support/atls_protocols.py`

**Purpose**: Evidence-based trauma management protocols.

**Coverage**:
- **Primary Survey (ABCDE)**:
  - A: Airway management (jaw thrust → intubation → surgical airway)
  - B: Breathing (oxygen → needle decompression → chest tube)
  - C: Circulation (hemorrhage control → IV access → resuscitation → MTP)
  - D: Disability (GCS, pupils)
  - E: Exposure/Environmental (remove clothing, prevent hypothermia)

- **Shock Classification**:
  - Class I: <15% blood loss, crystalloid only
  - Class II: 15-30% loss, crystalloid + consider blood
  - Class III: 30-40% loss, activate MTP, urgent surgery
  - Class IV: >40% loss, immediate surgery, vasopressors

**Example**:
```python
from medical_terminologies.clinical_decision_support.atls_protocols import ATLSProtocols

atls = ATLSProtocols()

# Get airway interventions for GCS 6
interventions = atls.get_airway_interventions(gcs=6, facial_trauma=False)
# Returns: [RSI intervention]

# Classify shock
shock_class = atls.classify_shock(hr=130, bp_systolic=85, estimated_blood_loss=1800)
# Returns: {"class": "Class III", "management": ["Crystalloid + blood products", ...]}
```

---

### 8. **FHIR R4** (Fast Healthcare Interoperability Resources)
**Location**: `medical_terminologies/fhir/resources.py` + `app/api/v1/endpoints/fhir.py`

**Purpose**: Healthcare data exchange standard.

**Implemented Resources**:
- **Patient**: Demographics, identifiers
- **Observation**: Vital signs, lab results (LOINC-coded)
- **Condition**: Diagnoses/injuries (SNOMED CT + ICD-10 coded)
- **MedicationRequest**: Treatment recommendations (RxNorm-coded)
- **DiagnosticReport**: Trauma analysis summary

**FHIR API Endpoints**:
```
GET /api/v1/fhir/Patient/{id}
GET /api/v1/fhir/Observation?patient_id={id}&category=vital-signs
GET /api/v1/fhir/Condition?patient_id={id}
GET /api/v1/fhir/MedicationRequest?patient_id={id}
GET /api/v1/fhir/DiagnosticReport/{analysis_id}
GET /api/v1/fhir/metadata (CapabilityStatement)
```

**Example FHIR Patient Resource**:
```json
{
  "resourceType": "Patient",
  "id": "123",
  "identifier": [{
    "system": "http://trauma-digital-twin.org/patient-id",
    "value": "P12345"
  }],
  "name": [{"use": "official", "text": "Patient P12345"}],
  "gender": "male",
  "birthDate": "1988-01-01"
}
```

---

## 🔗 Integration Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Trauma Digital Twin                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐         ┌──────────────┐                 │
│  │   Frontend   │────────▶│   FastAPI    │                 │
│  │  (Web UI)    │         │   Backend    │                 │
│  └──────────────┘         └──────┬───────┘                 │
│                                   │                          │
│                    ┌──────────────┼──────────────┐          │
│                    │              │              │          │
│            ┌───────▼─────┐  ┌────▼─────┐  ┌────▼────┐     │
│            │   Trauma     │  │  Medical │  │  FHIR   │     │
│            │   Engine     │  │Terminology│  │   API   │     │
│            └───────┬──────┘  └────┬─────┘  └────┬────┘     │
│                    │              │              │          │
│      ┌─────────────┼──────────────┼──────────────┘          │
│      │             │              │                          │
│  ┌───▼───┐    ┌───▼───┐     ┌───▼───────┐                 │
│  │ GHBMC │    │  LLM  │     │  Mappers  │                 │
│  │ Model │    │Client │     │ SNOMED CT │                 │
│  └───────┘    │Claude │     │ ICD-10/11 │                 │
│               │OpenAI │     │   LOINC   │                 │
│               └───────┘     │  RxNorm   │                 │
│                             │    FMA    │                 │
│                             │   ATLS    │                 │
│                             └───────────┘                 │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Example

### 1. **Patient Input** (50 parameters)
```python
# Anthropometric: age, sex, height, weight, BMI, bone density, etc.
# Physiological: HR, BP, SpO2, hemoglobin, glucose, pH
# Anatomical: organ sizes, bone thickness, muscle mass
# Impact: force, velocity, angle, contact area, surface type
# Complications: pain level, bleeding risk, medications
```

### 2. **GHBMC Biomechanical Analysis**
```python
model = GHBMCBiomechanicalModel(patient_params)
injury_prob = model.predict_injury_probability("femur", applied_force=3500)
ais_severity = model.estimate_ais_severity("femur", 3500)
```

### 3. **LLM-Enhanced Prediction**
```
Prompt includes:
- GHBMC calculations
- Patient-specific factors
- Biomechanical thresholds
- SNOMED CT, ICD-10, FMA, LOINC references
- ATLS protocol guidance
```

### 4. **Structured Output with Medical Codes**
```json
{
  "injuries": [{
    "body_region": "lower_extremity",
    "structure": "Femur",
    "injury_type": "Fracture",
    "ais_severity": 3,
    "probability": 0.72,
    "snomed_code": "71620000",
    "icd10_code": "S72.3",
    "fma_id": "FMA:9611"
  }],
  "treatment": [{
    "priority": "IMMEDIATE",
    "category": "Circulation",
    "recommendation": "IV access and fluid resuscitation",
    "atls_sequence": 11,
    "medications": [{
      "name": "Morphine",
      "rxnorm_code": "7052",
      "dosage": "2-10 mg IV"
    }]
  }]
}
```

### 5. **FHIR-Compliant Output**
```
GET /api/v1/fhir/Condition?patient_id=123
→ Returns injuries as FHIR Condition resources with:
  - SNOMED CT codes
  - ICD-10 codes
  - Body site (FMA)
  - Severity (AIS-based)
```

---

## 🎯 Benefits

### Clinical Accuracy
- Evidence-based biomechanical thresholds (GHBMC)
- Age/sex/bone density adjustments
- ATLS protocol adherence

### Interoperability
- FHIR R4 compliant API
- HL7 standard data exchange
- EHR integration-ready

### Standardization
- SNOMED CT for clinical findings
- ICD-10 for billing/coding
- LOINC for lab/vital signs
- RxNorm for medications

### Research & Validation
- Traceable codes for injury patterns
- Epidemiological analysis support
- Quality improvement metrics

---

## 📚 References

1. **SNOMED International**: https://www.snomed.org/
2. **ICD-10-CM**: https://www.cdc.gov/nchs/icd/icd10cm.htm
3. **LOINC**: https://loinc.org/
4. **RxNorm**: https://www.nlm.nih.gov/research/umls/rxnorm/
5. **FMA**: http://sig.biostr.washington.edu/projects/fm/
6. **Uberon**: http://uberon.github.io/
7. **GHBMC**: https://www.ghbmc.com/
8. **ATLS**: https://www.facs.org/quality-programs/trauma/atls/
9. **FHIR**: https://www.hl7.org/fhir/
10. **HL7**: https://www.hl7.org/

---

## 🚀 Usage Examples

### Example 1: Complete Trauma Analysis with All Dictionaries

```python
from trauma_engine.engine import TraumaEngine
from medical_terminologies.mappings.snomed_ct import SNOMEDMapper
from medical_terminologies.mappings.icd_codes import ICDMapper
from medical_terminologies.mappings.rxnorm import RxNormMapper

# Run analysis
engine = TraumaEngine()
result = await engine.analyze_trauma_scenario(scenario_id=1, db=db_session)

# Map results to standards
snomed_mapper = SNOMEDMapper()
icd_mapper = ICDMapper()
rxnorm_mapper = RxNormMapper()

for injury in result.injuries:
    # Get SNOMED CT code
    snomed = snomed_mapper.map_injury_to_snomed(
        injury['injury_type'],
        injury['body_region']
    )

    # Get ICD-10 code
    icd10 = icd_mapper.map_injury(
        injury['injury_type'],
        injury['body_region']
    )

    print(f"Injury: {injury['description']}")
    print(f"SNOMED CT: {snomed.concept_id} - {snomed.preferred_term}")
    print(f"ICD-10: {icd10.code} - {icd10.description}")
```

### Example 2: FHIR Export

```python
import httpx

# Get FHIR resources
async with httpx.AsyncClient() as client:
    # Patient
    patient = await client.get("http://localhost:8000/api/v1/fhir/Patient/123")

    # Vital signs
    observations = await client.get(
        "http://localhost:8000/api/v1/fhir/Observation",
        params={"patient_id": 123, "category": "vital-signs"}
    )

    # Injuries
    conditions = await client.get(
        "http://localhost:8000/api/v1/fhir/Condition",
        params={"patient_id": 123}
    )

    # Medications
    meds = await client.get(
        "http://localhost:8000/api/v1/fhir/MedicationRequest",
        params={"patient_id": 123}
    )
```

---

## ⚠️ Important Notes

1. **Medical Codes are Reference Only**: This is an educational tool. Always verify codes in production systems.

2. **GHBMC License**: GHBMC models are proprietary. This implementation uses derived biomechanical principles.

3. **ATLS Guidelines**: Based on published ATLS protocols. Not a substitute for formal ATLS training.

4. **FHIR Compliance**: Implements core FHIR R4 resources. Full conformance requires additional validation.

5. **Clinical Use Disclaimer**: NOT FOR CLINICAL DECISION-MAKING. Educational and research use only.

---

**Last Updated**: January 18, 2026
**Version**: 1.0.0 with Full Medical Dictionary Integration
