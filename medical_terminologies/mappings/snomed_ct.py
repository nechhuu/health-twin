"""
SNOMED CT (Systematized Nomenclature of Medicine - Clinical Terms) Mapping
Standard medical terminology for clinical concepts, findings, and procedures.
"""
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class SNOMEDConcept:
    """SNOMED CT concept."""
    concept_id: str
    fully_specified_name: str
    preferred_term: str
    semantic_tag: str


class SNOMEDMapper:
    """Maps trauma findings to SNOMED CT codes."""

    # Trauma-related SNOMED CT concepts
    INJURY_CONCEPTS = {
        # Head injuries
        "skull_fracture": SNOMEDConcept("263102004", "Fracture of skull (disorder)", "Skull fracture", "disorder"),
        "brain_contusion": SNOMEDConcept("262574004", "Contusion of brain (disorder)", "Brain contusion", "disorder"),
        "subdural_hematoma": SNOMEDConcept("95453001", "Subdural hematoma (disorder)", "Subdural hematoma", "disorder"),
        "epidural_hematoma": SNOMEDConcept("82522008", "Epidural hemorrhage (disorder)", "Epidural hemorrhage", "disorder"),
        "traumatic_brain_injury": SNOMEDConcept("127295002", "Traumatic brain injury (disorder)", "Traumatic brain injury", "disorder"),

        # Chest injuries
        "rib_fracture": SNOMEDConcept("33737001", "Fracture of rib (disorder)", "Rib fracture", "disorder"),
        "pneumothorax": SNOMEDConcept("36118008", "Pneumothorax (disorder)", "Pneumothorax", "disorder"),
        "hemothorax": SNOMEDConcept("46552005", "Hemothorax (disorder)", "Hemothorax", "disorder"),
        "lung_contusion": SNOMEDConcept("48277004", "Contusion of lung (disorder)", "Lung contusion", "disorder"),
        "cardiac_contusion": SNOMEDConcept("38495006", "Contusion of heart (disorder)", "Cardiac contusion", "disorder"),
        "flail_chest": SNOMEDConcept("79207007", "Flail chest (disorder)", "Flail chest", "disorder"),

        # Abdominal injuries
        "liver_laceration": SNOMEDConcept("432350008", "Laceration of liver (disorder)", "Liver laceration", "disorder"),
        "splenic_rupture": SNOMEDConcept("58389004", "Rupture of spleen (disorder)", "Splenic rupture", "disorder"),
        "kidney_laceration": SNOMEDConcept("262590000", "Laceration of kidney (disorder)", "Kidney laceration", "disorder"),
        "intestinal_perforation": SNOMEDConcept("12063002", "Perforation of intestine (disorder)", "Intestinal perforation", "disorder"),
        "pancreatic_injury": SNOMEDConcept("262619000", "Injury of pancreas (disorder)", "Pancreatic injury", "disorder"),

        # Extremity injuries
        "femur_fracture": SNOMEDConcept("71620000", "Fracture of femur (disorder)", "Femur fracture", "disorder"),
        "tibia_fracture": SNOMEDConcept("16114001", "Fracture of tibia (disorder)", "Tibia fracture", "disorder"),
        "humerus_fracture": SNOMEDConcept("33213005", "Fracture of humerus (disorder)", "Humerus fracture", "disorder"),
        "radius_fracture": SNOMEDConcept("58760003", "Fracture of radius (disorder)", "Radius fracture", "disorder"),
        "pelvic_fracture": SNOMEDConcept("312954006", "Fracture of pelvis (disorder)", "Pelvic fracture", "disorder"),

        # Spine injuries
        "vertebral_fracture": SNOMEDConcept("63687009", "Fracture of vertebral column (disorder)", "Vertebral fracture", "disorder"),
        "spinal_cord_injury": SNOMEDConcept("90584004", "Spinal cord injury (disorder)", "Spinal cord injury", "disorder"),

        # Soft tissue
        "laceration": SNOMEDConcept("312608009", "Laceration (morphologic abnormality)", "Laceration", "morphologic abnormality"),
        "contusion": SNOMEDConcept("125667009", "Contusion (morphologic abnormality)", "Contusion", "morphologic abnormality"),
        "hematoma": SNOMEDConcept("385494008", "Hematoma (morphologic abnormality)", "Hematoma", "morphologic abnormality"),

        # Complications
        "hemorrhagic_shock": SNOMEDConcept("50417007", "Hypovolemic shock (disorder)", "Hypovolemic shock", "disorder"),
        "respiratory_failure": SNOMEDConcept("65710008", "Acute respiratory failure (disorder)", "Acute respiratory failure", "disorder"),
        "cardiac_arrest": SNOMEDConcept("410429000", "Cardiac arrest (disorder)", "Cardiac arrest", "disorder"),
    }

    # Body structure codes
    BODY_STRUCTURES = {
        "head": SNOMEDConcept("69536005", "Head structure (body structure)", "Head", "body structure"),
        "neck": SNOMEDConcept("45048000", "Neck structure (body structure)", "Neck", "body structure"),
        "chest": SNOMEDConcept("51185008", "Thorax structure (body structure)", "Thorax", "body structure"),
        "abdomen": SNOMEDConcept("113345001", "Abdominal structure (body structure)", "Abdomen", "body structure"),
        "pelvis": SNOMEDConcept("12921003", "Pelvic structure (body structure)", "Pelvis", "body structure"),
        "spine": SNOMEDConcept("289959001", "Spinal structure (body structure)", "Spine", "body structure"),
        "upper_extremity": SNOMEDConcept("53120007", "Upper limb structure (body structure)", "Upper extremity", "body structure"),
        "lower_extremity": SNOMEDConcept("61685007", "Lower limb structure (body structure)", "Lower extremity", "body structure"),
    }

    def map_injury_to_snomed(self, injury_type: str, body_region: str) -> Optional[SNOMEDConcept]:
        """
        Map injury description to SNOMED CT concept.

        Args:
            injury_type: Type of injury (e.g., "fracture", "laceration")
            body_region: Body region affected

        Returns:
            SNOMED CT concept or None
        """
        # Normalize input
        injury_key = f"{body_region.lower()}_{injury_type.lower()}".replace(" ", "_")

        # Check for exact match
        if injury_key in self.INJURY_CONCEPTS:
            return self.INJURY_CONCEPTS[injury_key]

        # Try partial matches
        for key, concept in self.INJURY_CONCEPTS.items():
            if injury_type.lower() in key or body_region.lower() in key:
                return concept

        return None

    def get_body_structure_code(self, body_region: str) -> Optional[SNOMEDConcept]:
        """Get SNOMED CT body structure code."""
        return self.BODY_STRUCTURES.get(body_region.lower())

    def map_complications(self, complication_type: str) -> Optional[SNOMEDConcept]:
        """Map complication to SNOMED CT."""
        comp_key = complication_type.lower().replace(" ", "_")
        return self.INJURY_CONCEPTS.get(comp_key)

    def get_all_trauma_concepts(self) -> Dict[str, SNOMEDConcept]:
        """Get all trauma-related SNOMED CT concepts."""
        return self.INJURY_CONCEPTS.copy()
