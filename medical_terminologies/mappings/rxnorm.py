"""
RxNorm Medication Mapping
Standard nomenclature for medications and drug products.
"""
from typing import Dict, Optional, List
from dataclasses import dataclass


@dataclass
class RxNormConcept:
    """RxNorm medication concept."""
    rxcui: str  # RxNorm Concept Unique Identifier
    name: str
    term_type: str  # SCD (Semantic Clinical Drug), SBD (Semantic Branded Drug), etc.
    atc_code: Optional[str] = None  # ATC classification code


@dataclass
class MedicationRecommendation:
    """Medication recommendation with standard coding."""
    rxnorm: RxNormConcept
    indication: str
    route: str
    dose_range: str
    priority: str


class RxNormMapper:
    """Maps medications to RxNorm codes and provides trauma treatment recommendations."""

    # Pain Management
    ANALGESICS = {
        "morphine": RxNormConcept("7052", "Morphine", "IN", "N02AA01"),
        "fentanyl": RxNormConcept("4337", "Fentanyl", "IN", "N02AB03"),
        "hydromorphone": RxNormConcept("3423", "Hydromorphone", "IN", "N02AA03"),
        "ketamine": RxNormConcept("6102", "Ketamine", "IN", "N01AX03"),
        "acetaminophen": RxNormConcept("161", "Acetaminophen", "IN", "N02BE01"),
        "ibuprofen": RxNormConcept("5640", "Ibuprofen", "IN", "M01AE01"),
        "ketorolac": RxNormConcept("6142", "Ketorolac", "IN", "M01AB15"),
    }

    # Resuscitation & Hemodynamics
    RESUSCITATION = {
        "epinephrine": RxNormConcept("3992", "Epinephrine", "IN", "C01CA24"),
        "norepinephrine": RxNormConcept("7243", "Norepinephrine", "IN", "C01CA03"),
        "dopamine": RxNormConcept("3616", "Dopamine", "IN", "C01CA04"),
        "phenylephrine": RxNormConcept("8163", "Phenylephrine", "IN", "C01CA06"),
        "vasopressin": RxNormConcept("11171", "Vasopressin", "IN", "H01BA01"),
        "crystalloid_solution": RxNormConcept("202409", "Sodium Chloride 0.9% Injectable Solution", "SCD", "B05BB01"),
        "lactated_ringers": RxNormConcept("8" + "83", "Lactated Ringer's", "SCD", "B05BB02"),
    }

    # Hemostatic Agents
    HEMOSTATIC = {
        "tranexamic_acid": RxNormConcept("10690", "Tranexamic Acid", "IN", "B02AA02"),
        "aminocaproic_acid": RxNormConcept("646", "Aminocaproic Acid", "IN", "B02AA01"),
        "protamine": RxNormConcept("8787", "Protamine", "IN", "V03AB14"),
        "vitamin_k": RxNormConcept("11256", "Phytonadione", "IN", "B02BA01"),
        "fresh_frozen_plasma": RxNormConcept("1927840", "Fresh frozen plasma", "SCD", "B05AX03"),
        "platelets": RxNormConcept("1927854", "Platelets for transfusion", "SCD", "B05AX"),
        "packed_red_blood_cells": RxNormConcept("1927858", "Packed red blood cells", "SCD", "B05AX01"),
    }

    # Antibiotics (Prophylaxis)
    ANTIBIOTICS = {
        "cefazolin": RxNormConcept("2231", "Cefazolin", "IN", "J01DB04"),
        "ceftriaxone": RxNormConcept("2406", "Ceftriaxone", "IN", "J01DD04"),
        "vancomycin": RxNormConcept("11124", "Vancomycin", "IN", "J01XA01"),
        "piperacillin_tazobactam": RxNormConcept("141", "Piperacillin / Tazobactam", "IN", "J01CR05"),
        "metronidazole": RxNormConcept("6922", "Metronidazole", "IN", "J01XD01"),
    }

    # Sedation & Paralysis
    SEDATION = {
        "propofol": RxNormConcept("8782", "Propofol", "IN", "N01AX10"),
        "midazolam": RxNormConcept("6960", "Midazolam", "IN", "N05CD08"),
        "dexmedetomidine": RxNormConcept("134438", "Dexmedetomidine", "IN", "N05CM18"),
        "rocuronium": RxNormConcept("35296", "Rocuronium", "IN", "M03AC09"),
        "succinylcholine": RxNormConcept("9999", "Succinylcholine", "IN", "M03AB01"),
        "vecuronium": RxNormConcept("11170", "Vecuronium", "IN", "M03AC03"),
    }

    # Anticoagulation Reversal
    REVERSAL_AGENTS = {
        "protamine": RxNormConcept("8787", "Protamine", "IN", "V03AB14"),
        "vitamin_k": RxNormConcept("11256", "Phytonadione", "IN", "B02BA01"),
        "prothrombin_complex": RxNormConcept("1927872", "Prothrombin Complex Concentrate", "SCD", "B02BD"),
        "andexanet_alfa": RxNormConcept("1927878", "Andexanet Alfa", "IN", "V03AB37"),
        "idarucizumab": RxNormConcept("1927879", "Idarucizumab", "IN", "V03AB35"),
    }

    # Gastroprotection
    GI_PROTECTION = {
        "pantoprazole": RxNormConcept("7646", "Pantoprazole", "IN", "A02BC02"),
        "famotidine": RxNormConcept("4278", "Famotidine", "IN", "A02BA03"),
    }

    # Antiemetics
    ANTIEMETICS = {
        "ondansetron": RxNormConcept("7240", "Ondansetron", "IN", "A04AA01"),
        "metoclopramide": RxNormConcept("6915", "Metoclopramide", "IN", "A03FA01"),
    }

    def get_medication(self, medication_name: str) -> Optional[RxNormConcept]:
        """Get RxNorm code for medication."""
        all_meds = {
            **self.ANALGESICS,
            **self.RESUSCITATION,
            **self.HEMOSTATIC,
            **self.ANTIBIOTICS,
            **self.SEDATION,
            **self.REVERSAL_AGENTS,
            **self.GI_PROTECTION,
            **self.ANTIEMETICS
        }
        return all_meds.get(medication_name.lower())

    def get_trauma_medications(self, injury_severity: int, hemorrhage: bool, airway_compromise: bool) -> List[MedicationRecommendation]:
        """
        Get medication recommendations based on trauma severity.

        Args:
            injury_severity: ISS score
            hemorrhage: Whether hemorrhage is present
            airway_compromise: Whether airway is compromised

        Returns:
            List of medication recommendations
        """
        recommendations = []

        # Pain management (always)
        if injury_severity >= 15:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.ANALGESICS["fentanyl"],
                indication="Severe pain management",
                route="IV",
                dose_range="50-100 mcg IV",
                priority="IMMEDIATE"
            ))
        else:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.ANALGESICS["morphine"],
                indication="Pain management",
                route="IV",
                dose_range="2-10 mg IV",
                priority="URGENT"
            ))

        # Hemorrhage control
        if hemorrhage:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.HEMOSTATIC["tranexamic_acid"],
                indication="Hemorrhage control",
                route="IV",
                dose_range="1g IV over 10 min, then 1g over 8h",
                priority="IMMEDIATE"
            ))
            recommendations.append(MedicationRecommendation(
                rxnorm=self.RESUSCITATION["crystalloid_solution"],
                indication="Volume resuscitation",
                route="IV",
                dose_range="1-2L bolus",
                priority="IMMEDIATE"
            ))

        # Airway management
        if airway_compromise:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.SEDATION["propofol"],
                indication="Rapid sequence intubation - sedation",
                route="IV",
                dose_range="1-2 mg/kg IV",
                priority="IMMEDIATE"
            ))
            recommendations.append(MedicationRecommendation(
                rxnorm=self.SEDATION["rocuronium"],
                indication="Rapid sequence intubation - paralysis",
                route="IV",
                dose_range="0.6-1.2 mg/kg IV",
                priority="IMMEDIATE"
            ))

        # Antibiotic prophylaxis for open fractures or penetrating trauma
        if injury_severity >= 9:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.ANTIBIOTICS["cefazolin"],
                indication="Infection prophylaxis",
                route="IV",
                dose_range="2g IV q8h",
                priority="URGENT"
            ))

        # Stress ulcer prophylaxis
        if injury_severity >= 15:
            recommendations.append(MedicationRecommendation(
                rxnorm=self.GI_PROTECTION["pantoprazole"],
                indication="Stress ulcer prophylaxis",
                route="IV",
                dose_range="40 mg IV daily",
                priority="PRIORITY"
            ))

        return recommendations

    def get_all_medications(self) -> Dict[str, RxNormConcept]:
        """Get all medications."""
        return {
            **self.ANALGESICS,
            **self.RESUSCITATION,
            **self.HEMOSTATIC,
            **self.ANTIBIOTICS,
            **self.SEDATION,
            **self.REVERSAL_AGENTS,
            **self.GI_PROTECTION,
            **self.ANTIEMETICS
        }
