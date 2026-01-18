"""Prompt templates for trauma analysis."""
from typing import Dict, Any
import json


class TraumaPrompts:
    """Prompt templates for trauma medicine analysis."""

    @staticmethod
    def build_trauma_analysis_prompt(
        patient_data: Dict[str, Any],
        trauma_params: Dict[str, Any],
        physics_calculations: Dict[str, float]
    ) -> str:
        """
        Build comprehensive trauma analysis prompt.

        Args:
            patient_data: Dictionary with all patient measurements
            trauma_params: Dictionary with trauma scenario and impact parameters
            physics_calculations: Calculated physics values

        Returns:
            Formatted prompt string
        """
        return f"""You are a trauma medicine specialist AI. Analyze the following patient data and trauma parameters to predict injuries and recommend treatment.

**PATIENT DATA:**

Anthropometric:
- Age: {patient_data.get('anthropometric', {}).get('age')} years
- Sex: {patient_data.get('anthropometric', {}).get('sex')}
- Height: {patient_data.get('anthropometric', {}).get('height')} cm
- Weight: {patient_data.get('anthropometric', {}).get('weight')} kg
- BMI: {patient_data.get('anthropometric', {}).get('bmi')}
- Limb Length: {patient_data.get('anthropometric', {}).get('limb_length')} cm
- Chest Circumference: {patient_data.get('anthropometric', {}).get('chest_circumference')} cm
- Abdominal Circumference: {patient_data.get('anthropometric', {}).get('abdominal_circumference')} cm
- Lung Volume: {patient_data.get('anthropometric', {}).get('lung_volume')} L
- Bone Density: {patient_data.get('anthropometric', {}).get('bone_density')} g/cm²

Physiological (Baseline):
- Heart Rate: {patient_data.get('physiological', {}).get('heart_rate')} bpm
- BP: {patient_data.get('physiological', {}).get('bp_systolic')}/{patient_data.get('physiological', {}).get('bp_diastolic')} mmHg
- MAP: {patient_data.get('physiological', {}).get('map')} mmHg
- Respiratory Rate: {patient_data.get('physiological', {}).get('respiratory_rate')} breaths/min
- SpO2: {patient_data.get('physiological', {}).get('spo2')}%
- Temperature: {patient_data.get('physiological', {}).get('temperature')}°C
- Blood pH: {patient_data.get('physiological', {}).get('blood_ph')}
- Hemoglobin: {patient_data.get('physiological', {}).get('hemoglobin')} g/dL
- Glucose: {patient_data.get('physiological', {}).get('glucose')} mg/dL

Anatomical:
- Liver Size: {patient_data.get('anatomical', {}).get('liver_size')} cm
- Spleen Size: {patient_data.get('anatomical', {}).get('spleen_size')} cm
- Kidney Size: {patient_data.get('anatomical', {}).get('kidney_size')} cm
- Heart Size: {patient_data.get('anatomical', {}).get('heart_size')} cm
- Lung Size: {patient_data.get('anatomical', {}).get('lung_size')} cm
- Bone Thickness: {patient_data.get('anatomical', {}).get('bone_thickness')} mm
- Muscle Mass: {patient_data.get('anatomical', {}).get('muscle_mass')} kg
- Joint Strength: {patient_data.get('anatomical', {}).get('joint_strength')} units
- Brain Volume: {patient_data.get('anatomical', {}).get('brain_volume')} cm³
- Skull Thickness: {patient_data.get('anatomical', {}).get('skull_thickness')} mm

**TRAUMA SCENARIO:**
Type: {trauma_params.get('scenario_type', 'Unknown')}
Description: {trauma_params.get('description', 'N/A')}

**IMPACT PARAMETERS:**
- Force: {trauma_params.get('impact', {}).get('force')} N
- Direction: {trauma_params.get('impact', {}).get('direction')}
- Application Point: {trauma_params.get('impact', {}).get('application_point')}
- Object Mass: {trauma_params.get('impact', {}).get('object_mass')} kg
- Velocity: {trauma_params.get('impact', {}).get('velocity')} m/s
- Collision Angle: {trauma_params.get('impact', {}).get('collision_angle')}°
- Contact Area: {trauma_params.get('impact', {}).get('contact_area')} cm²
- Surface Type: {trauma_params.get('impact', {}).get('surface_type')}

**CALCULATED PHYSICS:**
- Impact Energy: {physics_calculations.get('impact_energy', 0)} J
- Impact Pressure: {physics_calculations.get('impact_pressure', 0)} MPa
- Momentum: {physics_calculations.get('momentum', 0)} kg·m/s
- Stopping Distance: {physics_calculations.get('stopping_distance', 0)} m

**COMPLICATIONS/MEDICATIONS:**
- Pain Level: {trauma_params.get('complications', {}).get('pain_level', 0)}/10
- Pre-existing Risks:
  - Shock: {trauma_params.get('complications', {}).get('shock_risk', 0)}
  - Bleeding: {trauma_params.get('complications', {}).get('bleeding_probability', 0)}
  - Organ Compression: {trauma_params.get('complications', {}).get('organ_compression_risk', 0)}
  - Cardiac Arrest: {trauma_params.get('complications', {}).get('cardiac_arrest_risk', 0)}
  - Respiratory Failure: {trauma_params.get('complications', {}).get('respiratory_failure_risk', 0)}
- Active Medications:
  - Anesthetic: {trauma_params.get('complications', {}).get('anesthetic_concentration', 0)} mg/dL
  - Opioid: {trauma_params.get('complications', {}).get('opioid_concentration', 0)} mg/dL
  - Anticoagulant: {trauma_params.get('complications', {}).get('anticoagulant_concentration', 0)} mg/dL
  - Antibiotic: {trauma_params.get('complications', {}).get('antibiotic_concentration', 0)} mg/dL

**TASK:**
Based on the above data, provide a comprehensive trauma analysis. Consider biomechanical thresholds, injury patterns, patient-specific factors, and medical literature.

**IMPORTANT - USE STANDARDIZED MEDICAL TERMINOLOGIES:**
- Use SNOMED CT codes for anatomical structures and clinical findings
- Use ICD-10 codes for injury diagnoses
- Use FMA/Uberon codes for precise anatomical location
- Use LOINC codes for vital signs and laboratory values
- Use RxNorm codes for medication recommendations
- Follow ATLS (Advanced Trauma Life Support) protocols for treatment priorities
- Apply GHBMC biomechanical injury thresholds for probability calculations

**RESPOND IN VALID JSON FORMAT WITH THE FOLLOWING STRUCTURE:**

{{
  "injuries": [
    {{
      "body_region": "string (head, neck, chest, abdomen, pelvis, extremities, spine)",
      "structure": "string (specific anatomical structure - use FMA preferred names)",
      "injury_type": "string (fracture, laceration, contusion, hematoma, etc.)",
      "ais_severity": integer (1-6 where 1=minor, 6=maximal/unsurvivable),
      "probability": float (0-1),
      "description": "string (detailed injury description)",
      "snomed_code": "string (SNOMED CT concept ID)",
      "icd10_code": "string (ICD-10-CM code)",
      "fma_id": "string (FMA anatomical structure ID)"
    }}
  ],
  "iss_score": integer (sum of squares of top 3 AIS scores),
  "survival_probability": float (0-1),
  "physiology_timeline": [
    {{
      "time_minutes": integer,
      "heart_rate": integer,
      "bp_systolic": integer,
      "bp_diastolic": integer,
      "spo2": float,
      "hemoglobin": float
    }}
  ],
  "complications": [
    {{
      "type": "string (hemorrhagic shock, respiratory failure, cardiac arrest, etc.)",
      "probability": float (0-1),
      "onset_hours": float,
      "severity": "string (mild, moderate, severe, critical)"
    }}
  ],
  "treatment": [
    {{
      "priority": "string (IMMEDIATE, URGENT, PRIORITY, ROUTINE - follow ATLS priorities)",
      "category": "string (resuscitation, airway, surgical, medical, monitoring, etc.)",
      "recommendation": "string (specific treatment recommendation)",
      "rationale": "string (clinical reasoning)",
      "atls_sequence": integer (order in ATLS primary survey if applicable),
      "medications": [
        {{
          "name": "string (generic medication name)",
          "rxnorm_code": "string (RxNorm RXCUI)",
          "dosage": "string (recommended dose and route)",
          "indication": "string (reason for medication)"
        }}
      ]
    }}
  ]
}}

**GUIDELINES:**
1. Use AIS (Abbreviated Injury Scale) 1-6 for severity scoring
2. Calculate ISS from the top 3 AIS scores: ISS = AIS₁² + AIS₂² + AIS₃²
3. Base injury predictions on biomechanical thresholds and impact physics (GHBMC model)
4. Consider patient-specific factors (age, sex, bone density, organ sizes)
5. Predict physiological response over time (0, 15, 30, 60 minutes)
6. Prioritize treatment recommendations appropriately following ATLS protocols
7. Be realistic and evidence-based in predictions
8. Use standardized medical coding:
   - SNOMED CT for anatomical structures and clinical findings
   - ICD-10-CM for injury diagnoses
   - FMA for precise anatomical locations (e.g., FMA:50801 for brain)
   - RxNorm for medications (e.g., RXCUI:7052 for Morphine)
   - LOINC for vital signs and labs
9. Apply ATLS primary survey sequence (ABCDE):
   - A: Airway with C-spine protection
   - B: Breathing and ventilation
   - C: Circulation with hemorrhage control
   - D: Disability (neurological status)
   - E: Exposure/Environmental control
10. Use evidence-based biomechanical injury thresholds:
    - Skull fracture: >4000N force
    - Rib fracture: >1000N per rib
    - Femur fracture: >4000N
    - Brain injury: >80g acceleration for concussion, >200g for severe TBI
    - Liver laceration: >30 kPa pressure
    - Spleen rupture: >20 kPa pressure

Return ONLY the JSON object, no additional text or explanation."""

    @staticmethod
    def validate_response_format(response: Dict[str, Any]) -> bool:
        """
        Validate that the LLM response has the expected format.

        Args:
            response: Parsed JSON response from LLM

        Returns:
            True if valid, False otherwise
        """
        required_keys = ['injuries', 'iss_score', 'survival_probability',
                        'physiology_timeline', 'complications', 'treatment']

        return all(key in response for key in required_keys)
