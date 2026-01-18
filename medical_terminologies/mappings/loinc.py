"""
LOINC (Logical Observation Identifiers Names and Codes) Mapping
Standard codes for laboratory tests, vital signs, and clinical observations.
"""
from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class LOINCCode:
    """LOINC code representation."""
    code: str
    long_common_name: str
    component: str
    property: str
    time_aspect: str
    system: str
    scale_type: str
    method_type: Optional[str] = None


class LOINCMapper:
    """Maps clinical observations to LOINC codes."""

    # Vital Signs
    VITAL_SIGNS = {
        "heart_rate": LOINCCode(
            "8867-4",
            "Heart rate",
            "Heart rate",
            "NRat",
            "Pt",
            "XXX",
            "Qn"
        ),
        "bp_systolic": LOINCCode(
            "8480-6",
            "Systolic blood pressure",
            "Systolic blood pressure",
            "Pres",
            "Pt",
            "Arterial system",
            "Qn"
        ),
        "bp_diastolic": LOINCCode(
            "8462-4",
            "Diastolic blood pressure",
            "Diastolic blood pressure",
            "Pres",
            "Pt",
            "Arterial system",
            "Qn"
        ),
        "map": LOINCCode(
            "8478-0",
            "Mean blood pressure",
            "Mean blood pressure",
            "Pres",
            "Pt",
            "Arterial system",
            "Qn"
        ),
        "respiratory_rate": LOINCCode(
            "9279-1",
            "Respiratory rate",
            "Respiratory rate",
            "NRat",
            "Pt",
            "XXX",
            "Qn"
        ),
        "spo2": LOINCCode(
            "59408-5",
            "Oxygen saturation in Arterial blood by Pulse oximetry",
            "Oxygen saturation",
            "SFr",
            "Pt",
            "Arterial blood",
            "Qn",
            "Pulse oximetry"
        ),
        "temperature": LOINCCode(
            "8310-5",
            "Body temperature",
            "Body temperature",
            "Temp",
            "Pt",
            "XXX",
            "Qn"
        ),
    }

    # Laboratory Values
    LABORATORY_TESTS = {
        "hemoglobin": LOINCCode(
            "718-7",
            "Hemoglobin [Mass/volume] in Blood",
            "Hemoglobin",
            "MCnc",
            "Pt",
            "Blood",
            "Qn"
        ),
        "glucose": LOINCCode(
            "2345-7",
            "Glucose [Mass/volume] in Serum or Plasma",
            "Glucose",
            "MCnc",
            "Pt",
            "Serum/Plasma",
            "Qn"
        ),
        "blood_ph": LOINCCode(
            "2744-1",
            "pH of Blood",
            "pH",
            "Log",
            "Pt",
            "Blood",
            "Qn"
        ),
        "lactate": LOINCCode(
            "2524-7",
            "Lactate [Moles/volume] in Blood",
            "Lactate",
            "SCnc",
            "Pt",
            "Blood",
            "Qn"
        ),
        "base_excess": LOINCCode(
            "1925-7",
            "Base excess in Blood by calculation",
            "Base excess",
            "Moles",
            "Pt",
            "Blood",
            "Qn"
        ),
        "hematocrit": LOINCCode(
            "20570-8",
            "Hematocrit [Volume Fraction] of Blood",
            "Hematocrit",
            "VFr",
            "Pt",
            "Blood",
            "Qn"
        ),
        "platelet_count": LOINCCode(
            "777-3",
            "Platelets [#/volume] in Blood",
            "Platelets",
            "NCnc",
            "Pt",
            "Blood",
            "Qn"
        ),
        "white_blood_cell_count": LOINCCode(
            "6690-2",
            "Leukocytes [#/volume] in Blood",
            "Leukocytes",
            "NCnc",
            "Pt",
            "Blood",
            "Qn"
        ),
        "troponin": LOINCCode(
            "10839-9",
            "Troponin I [Mass/volume] in Serum or Plasma",
            "Troponin I",
            "MCnc",
            "Pt",
            "Serum/Plasma",
            "Qn"
        ),
        "creatinine": LOINCCode(
            "2160-0",
            "Creatinine [Mass/volume] in Serum or Plasma",
            "Creatinine",
            "MCnc",
            "Pt",
            "Serum/Plasma",
            "Qn"
        ),
        "bun": LOINCCode(
            "3094-0",
            "Urea nitrogen [Mass/volume] in Serum or Plasma",
            "Urea nitrogen",
            "MCnc",
            "Pt",
            "Serum/Plasma",
            "Qn"
        ),
    }

    # Coagulation Studies
    COAGULATION_TESTS = {
        "pt": LOINCCode(
            "5902-2",
            "Prothrombin time (PT)",
            "Prothrombin time",
            "Time",
            "Pt",
            "Platelet poor plasma",
            "Qn"
        ),
        "ptt": LOINCCode(
            "3173-2",
            "Partial thromboplastin time (PTT)",
            "Partial thromboplastin time",
            "Time",
            "Pt",
            "Platelet poor plasma",
            "Qn"
        ),
        "inr": LOINCCode(
            "6301-6",
            "INR in Platelet poor plasma by Coagulation assay",
            "INR",
            "ARat",
            "Pt",
            "Platelet poor plasma",
            "Qn"
        ),
        "fibrinogen": LOINCCode(
            "3255-7",
            "Fibrinogen [Mass/volume] in Platelet poor plasma",
            "Fibrinogen",
            "MCnc",
            "Pt",
            "Platelet poor plasma",
            "Qn"
        ),
        "d_dimer": LOINCCode(
            "48065-7",
            "D-dimer [Mass/volume] in Platelet poor plasma",
            "D-dimer",
            "MCnc",
            "Pt",
            "Platelet poor plasma",
            "Qn"
        ),
    }

    # Arterial Blood Gas
    ABG_TESTS = {
        "pao2": LOINCCode(
            "2703-7",
            "Oxygen [Partial pressure] in Arterial blood",
            "Oxygen",
            "PPres",
            "Pt",
            "Arterial blood",
            "Qn"
        ),
        "paco2": LOINCCode(
            "2019-8",
            "Carbon dioxide [Partial pressure] in Arterial blood",
            "Carbon dioxide",
            "PPres",
            "Pt",
            "Arterial blood",
            "Qn"
        ),
        "arterial_ph": LOINCCode(
            "2744-1",
            "pH of Arterial blood",
            "pH",
            "Log",
            "Pt",
            "Arterial blood",
            "Qn"
        ),
        "bicarbonate": LOINCCode(
            "1960-4",
            "Bicarbonate [Moles/volume] in Arterial blood",
            "Bicarbonate",
            "SCnc",
            "Pt",
            "Arterial blood",
            "Qn"
        ),
    }

    # Trauma-specific observations
    TRAUMA_OBSERVATIONS = {
        "glasgow_coma_scale": LOINCCode(
            "9269-2",
            "Glasgow coma score total",
            "Glasgow coma score",
            "Score",
            "Pt",
            "XXX",
            "Qn"
        ),
        "injury_severity_score": LOINCCode(
            "75299-5",
            "Injury severity score",
            "Injury severity score",
            "Score",
            "Pt",
            "XXX",
            "Qn"
        ),
        "revised_trauma_score": LOINCCode(
            "80315-4",
            "Revised Trauma Score",
            "Revised trauma score",
            "Score",
            "Pt",
            "XXX",
            "Qn"
        ),
    }

    def get_vital_sign_code(self, vital_sign: str) -> Optional[LOINCCode]:
        """Get LOINC code for vital sign."""
        return self.VITAL_SIGNS.get(vital_sign.lower())

    def get_lab_code(self, lab_test: str) -> Optional[LOINCCode]:
        """Get LOINC code for laboratory test."""
        return self.LABORATORY_TESTS.get(lab_test.lower())

    def get_coagulation_code(self, test: str) -> Optional[LOINCCode]:
        """Get LOINC code for coagulation test."""
        return self.COAGULATION_TESTS.get(test.lower())

    def get_abg_code(self, test: str) -> Optional[LOINCCode]:
        """Get LOINC code for arterial blood gas test."""
        return self.ABG_TESTS.get(test.lower())

    def get_trauma_observation_code(self, observation: str) -> Optional[LOINCCode]:
        """Get LOINC code for trauma-specific observation."""
        return self.TRAUMA_OBSERVATIONS.get(observation.lower())

    def get_all_codes(self) -> Dict[str, LOINCCode]:
        """Get all LOINC codes."""
        return {
            **self.VITAL_SIGNS,
            **self.LABORATORY_TESTS,
            **self.COAGULATION_TESTS,
            **self.ABG_TESTS,
            **self.TRAUMA_OBSERVATIONS
        }
