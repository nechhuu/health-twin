"""
ICD-10 and ICD-11 Mapping
International Classification of Diseases for diagnosis coding and billing.
"""
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class ICDCode:
    """ICD code representation."""
    code: str
    description: str
    version: str  # "ICD-10" or "ICD-11"
    category: str


class ICD10Mapper:
    """Maps injuries to ICD-10-CM codes."""

    # S00-S99: Injuries to specific body regions
    INJURY_CODES = {
        # Head injuries (S00-S09)
        "skull_fracture": ICDCode("S02.0", "Fracture of vault of skull", "ICD-10", "Head"),
        "skull_base_fracture": ICDCode("S02.1", "Fracture of base of skull", "ICD-10", "Head"),
        "brain_contusion": ICDCode("S06.3", "Focal traumatic brain injury", "ICD-10", "Head"),
        "subdural_hematoma": ICDCode("S06.5", "Traumatic subdural hemorrhage", "ICD-10", "Head"),
        "epidural_hematoma": ICDCode("S06.4", "Epidural hemorrhage", "ICD-10", "Head"),
        "diffuse_brain_injury": ICDCode("S06.2", "Diffuse traumatic brain injury", "ICD-10", "Head"),

        # Neck injuries (S10-S19)
        "cervical_spine_fracture": ICDCode("S12.0", "Fracture of first cervical vertebra", "ICD-10", "Neck"),
        "spinal_cord_injury_cervical": ICDCode("S14.0", "Concussion and edema of cervical spinal cord", "ICD-10", "Neck"),

        # Thorax injuries (S20-S29)
        "rib_fracture": ICDCode("S22.3", "Fracture of rib", "ICD-10", "Chest"),
        "sternum_fracture": ICDCode("S22.2", "Fracture of sternum", "ICD-10", "Chest"),
        "flail_chest": ICDCode("S22.5", "Flail chest", "ICD-10", "Chest"),
        "pneumothorax": ICDCode("S27.0", "Traumatic pneumothorax", "ICD-10", "Chest"),
        "hemothorax": ICDCode("S27.1", "Traumatic hemothorax", "ICD-10", "Chest"),
        "lung_contusion": ICDCode("S27.3", "Other and unspecified injuries of lung", "ICD-10", "Chest"),
        "cardiac_contusion": ICDCode("S26.0", "Injury of heart with hemopericardium", "ICD-10", "Chest"),
        "aortic_injury": ICDCode("S25.0", "Injury of thoracic aorta", "ICD-10", "Chest"),

        # Abdomen injuries (S30-S39)
        "liver_laceration": ICDCode("S36.1", "Injury of liver and gallbladder", "ICD-10", "Abdomen"),
        "splenic_rupture": ICDCode("S36.0", "Injury of spleen", "ICD-10", "Abdomen"),
        "kidney_laceration": ICDCode("S37.0", "Injury of kidney", "ICD-10", "Abdomen"),
        "pancreatic_injury": ICDCode("S36.2", "Injury of pancreas", "ICD-10", "Abdomen"),
        "intestinal_perforation": ICDCode("S36.4", "Injury of small intestine", "ICD-10", "Abdomen"),
        "bladder_injury": ICDCode("S37.2", "Injury of bladder", "ICD-10", "Abdomen"),

        # Pelvis injuries (S30-S39)
        "pelvic_fracture": ICDCode("S32.5", "Fracture of pubis", "ICD-10", "Pelvis"),
        "acetabular_fracture": ICDCode("S32.4", "Fracture of acetabulum", "ICD-10", "Pelvis"),

        # Spine injuries (S10-S39)
        "thoracic_spine_fracture": ICDCode("S22.0", "Fracture of thoracic vertebra", "ICD-10", "Spine"),
        "lumbar_spine_fracture": ICDCode("S32.0", "Fracture of lumbar vertebra", "ICD-10", "Spine"),
        "spinal_cord_injury_thoracic": ICDCode("S24.0", "Concussion and edema of thoracic spinal cord", "ICD-10", "Spine"),

        # Upper extremity injuries (S40-S69)
        "clavicle_fracture": ICDCode("S42.0", "Fracture of clavicle", "ICD-10", "Upper Extremity"),
        "scapula_fracture": ICDCode("S42.1", "Fracture of scapula", "ICD-10", "Upper Extremity"),
        "humerus_fracture": ICDCode("S42.3", "Fracture of shaft of humerus", "ICD-10", "Upper Extremity"),
        "radius_fracture": ICDCode("S52.5", "Fracture of lower end of radius", "ICD-10", "Upper Extremity"),
        "ulna_fracture": ICDCode("S52.2", "Fracture of shaft of ulna", "ICD-10", "Upper Extremity"),

        # Lower extremity injuries (S70-S99)
        "femur_fracture": ICDCode("S72.3", "Fracture of shaft of femur", "ICD-10", "Lower Extremity"),
        "hip_fracture": ICDCode("S72.0", "Fracture of neck of femur", "ICD-10", "Lower Extremity"),
        "tibia_fracture": ICDCode("S82.2", "Fracture of shaft of tibia", "ICD-10", "Lower Extremity"),
        "fibula_fracture": ICDCode("S82.4", "Fracture of fibula alone", "ICD-10", "Lower Extremity"),
        "ankle_fracture": ICDCode("S82.5", "Fracture of medial malleolus", "ICD-10", "Lower Extremity"),
    }

    # T codes: Complications and systemic conditions
    COMPLICATION_CODES = {
        "hemorrhagic_shock": ICDCode("T79.4", "Traumatic shock", "ICD-10", "Complications"),
        "hypovolemic_shock": ICDCode("R57.1", "Hypovolemic shock", "ICD-10", "Complications"),
        "respiratory_failure": ICDCode("J96.0", "Acute respiratory failure", "ICD-10", "Complications"),
        "acute_kidney_injury": ICDCode("N17.9", "Acute kidney failure, unspecified", "ICD-10", "Complications"),
        "fat_embolism": ICDCode("T79.1", "Fat embolism (traumatic)", "ICD-10", "Complications"),
        "compartment_syndrome": ICDCode("T79.A", "Traumatic compartment syndrome", "ICD-10", "Complications"),
        "cardiac_arrest": ICDCode("I46.9", "Cardiac arrest, cause unspecified", "ICD-10", "Complications"),
        "disseminated_intravascular_coagulation": ICDCode("D65", "Disseminated intravascular coagulation", "ICD-10", "Complications"),
    }

    def map_injury_to_icd10(self, injury_type: str, body_region: str) -> Optional[ICDCode]:
        """Map injury to ICD-10 code."""
        injury_key = f"{body_region.lower().replace(' ', '_')}_{injury_type.lower().replace(' ', '_')}"

        # Try exact match
        if injury_key in self.INJURY_CODES:
            return self.INJURY_CODES[injury_key]

        # Try injury type alone
        if injury_type.lower().replace(" ", "_") in self.INJURY_CODES:
            return self.INJURY_CODES[injury_type.lower().replace(" ", "_")]

        # Partial matching
        for key, code in self.INJURY_CODES.items():
            if injury_type.lower() in key or body_region.lower().replace(" ", "_") in key:
                return code

        return None

    def map_complication_to_icd10(self, complication: str) -> Optional[ICDCode]:
        """Map complication to ICD-10 code."""
        comp_key = complication.lower().replace(" ", "_")
        return self.COMPLICATION_CODES.get(comp_key)

    def get_all_trauma_codes(self) -> Dict[str, ICDCode]:
        """Get all trauma ICD-10 codes."""
        return {**self.INJURY_CODES, **self.COMPLICATION_CODES}


class ICD11Mapper:
    """Maps injuries to ICD-11 codes (latest version)."""

    INJURY_CODES = {
        # Head injuries
        "traumatic_brain_injury": ICDCode("NA07", "Traumatic brain injury", "ICD-11", "Head"),
        "skull_fracture": ICDCode("NA00.0", "Fracture of skull", "ICD-11", "Head"),
        "intracranial_hemorrhage": ICDCode("NA07.2", "Traumatic intracranial hemorrhage", "ICD-11", "Head"),

        # Thorax
        "rib_fracture": ICDCode("NA40.2", "Fracture of rib", "ICD-11", "Chest"),
        "pneumothorax": ICDCode("NA41.0", "Traumatic pneumothorax", "ICD-11", "Chest"),

        # Abdomen
        "liver_injury": ICDCode("NA43.0", "Injury of liver", "ICD-11", "Abdomen"),
        "splenic_injury": ICDCode("NA43.1", "Injury of spleen", "ICD-11", "Abdomen"),

        # Extremities
        "femur_fracture": ICDCode("NA80.2", "Fracture of femur", "ICD-11", "Lower Extremity"),
        "humerus_fracture": ICDCode("NA60.3", "Fracture of humerus", "ICD-11", "Upper Extremity"),
    }

    def map_injury_to_icd11(self, injury_type: str, body_region: str) -> Optional[ICDCode]:
        """Map injury to ICD-11 code."""
        injury_key = injury_type.lower().replace(" ", "_")

        if injury_key in self.INJURY_CODES:
            return self.INJURY_CODES[injury_key]

        for key, code in self.INJURY_CODES.items():
            if injury_type.lower() in key:
                return code

        return None


class ICDMapper:
    """Combined ICD-10 and ICD-11 mapper."""

    def __init__(self):
        self.icd10 = ICD10Mapper()
        self.icd11 = ICD11Mapper()

    def map_injury(self, injury_type: str, body_region: str, version: str = "ICD-10") -> Optional[ICDCode]:
        """
        Map injury to ICD code.

        Args:
            injury_type: Type of injury
            body_region: Body region
            version: "ICD-10" or "ICD-11"

        Returns:
            ICD code or None
        """
        if version == "ICD-10":
            return self.icd10.map_injury_to_icd10(injury_type, body_region)
        elif version == "ICD-11":
            return self.icd11.map_injury_to_icd11(injury_type, body_region)
        return None

    def map_complication(self, complication: str, version: str = "ICD-10") -> Optional[ICDCode]:
        """Map complication to ICD code."""
        if version == "ICD-10":
            return self.icd10.map_complication_to_icd10(complication)
        return None
