"""
FMA (Foundational Model of Anatomy) and Uberon Ontology Mapping
Provides precise anatomical structure identification for trauma analysis.
"""
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class AnatomicalStructure:
    """Anatomical structure with FMA and Uberon codes."""
    fma_id: str
    uberon_id: str
    name: str
    preferred_name: str
    parent_structure: Optional[str] = None
    related_snomed: Optional[str] = None


class FMAMapper:
    """Maps body regions to FMA (Foundational Model of Anatomy) codes."""

    ANATOMICAL_STRUCTURES = {
        # Head structures
        "skull": AnatomicalStructure(
            "FMA:46565",
            "UBERON:0003129",
            "Skull",
            "Cranium",
            None,
            "123037004"
        ),
        "brain": AnatomicalStructure(
            "FMA:50801",
            "UBERON:0000955",
            "Brain",
            "Encephalon",
            "skull",
            "12738006"
        ),
        "cerebrum": AnatomicalStructure(
            "FMA:61817",
            "UBERON:0001890",
            "Cerebrum",
            "Cerebrum",
            "brain",
            "83678007"
        ),
        "frontal_lobe": AnatomicalStructure(
            "FMA:61824",
            "UBERON:0000101",
            "Frontal lobe",
            "Frontal lobe of brain",
            "cerebrum",
            "83251001"
        ),

        # Spine and spinal cord
        "vertebral_column": AnatomicalStructure(
            "FMA:7155",
            "UBERON:0001130",
            "Vertebral column",
            "Spine",
            None,
            "421060004"
        ),
        "cervical_vertebra": AnatomicalStructure(
            "FMA:9048",
            "UBERON:0002412",
            "Cervical vertebra",
            "Cervical spine",
            "vertebral_column",
            "122494005"
        ),
        "thoracic_vertebra": AnatomicalStructure(
            "FMA:9072",
            "UBERON:0002347",
            "Thoracic vertebra",
            "Thoracic spine",
            "vertebral_column",
            "122495006"
        ),
        "lumbar_vertebra": AnatomicalStructure(
            "FMA:9921",
            "UBERON:0002414",
            "Lumbar vertebra",
            "Lumbar spine",
            "vertebral_column",
            "122496007"
        ),
        "spinal_cord": AnatomicalStructure(
            "FMA:7647",
            "UBERON:0002240",
            "Spinal cord",
            "Medulla spinalis",
            "vertebral_column",
            "2748008"
        ),

        # Thorax
        "thorax": AnatomicalStructure(
            "FMA:9576",
            "UBERON:0000915",
            "Thorax",
            "Chest",
            None,
            "51185008"
        ),
        "rib": AnatomicalStructure(
            "FMA:7574",
            "UBERON:0002228",
            "Rib",
            "Costa",
            "thorax",
            "113197003"
        ),
        "sternum": AnatomicalStructure(
            "FMA:7485",
            "UBERON:0000975",
            "Sternum",
            "Breastbone",
            "thorax",
            "56873002"
        ),
        "lung": AnatomicalStructure(
            "FMA:7195",
            "UBERON:0002048",
            "Lung",
            "Pulmo",
            "thorax",
            "39607008"
        ),
        "heart": AnatomicalStructure(
            "FMA:7088",
            "UBERON:0000948",
            "Heart",
            "Cor",
            "thorax",
            "80891009"
        ),
        "aorta": AnatomicalStructure(
            "FMA:3734",
            "UBERON:0000947",
            "Aorta",
            "Aorta",
            "heart",
            "15825003"
        ),

        # Abdomen
        "abdomen": AnatomicalStructure(
            "FMA:9577",
            "UBERON:0000916",
            "Abdomen",
            "Abdomen",
            None,
            "818983003"
        ),
        "liver": AnatomicalStructure(
            "FMA:7197",
            "UBERON:0002107",
            "Liver",
            "Hepar",
            "abdomen",
            "10200004"
        ),
        "spleen": AnatomicalStructure(
            "FMA:7196",
            "UBERON:0002106",
            "Spleen",
            "Lien",
            "abdomen",
            "78961009"
        ),
        "kidney": AnatomicalStructure(
            "FMA:7203",
            "UBERON:0002113",
            "Kidney",
            "Ren",
            "abdomen",
            "64033007"
        ),
        "pancreas": AnatomicalStructure(
            "FMA:7198",
            "UBERON:0001264",
            "Pancreas",
            "Pancreas",
            "abdomen",
            "15776009"
        ),
        "small_intestine": AnatomicalStructure(
            "FMA:7200",
            "UBERON:0002108",
            "Small intestine",
            "Intestinum tenue",
            "abdomen",
            "30315005"
        ),
        "large_intestine": AnatomicalStructure(
            "FMA:7201",
            "UBERON:0000059",
            "Large intestine",
            "Intestinum crassum",
            "abdomen",
            "71854001"
        ),

        # Pelvis
        "pelvis": AnatomicalStructure(
            "FMA:9578",
            "UBERON:0002355",
            "Pelvis",
            "Pelvis",
            None,
            "12921003"
        ),
        "bladder": AnatomicalStructure(
            "FMA:15900",
            "UBERON:0001255",
            "Urinary bladder",
            "Vesica urinaria",
            "pelvis",
            "89837001"
        ),

        # Upper extremity
        "upper_extremity": AnatomicalStructure(
            "FMA:7183",
            "UBERON:0002102",
            "Upper extremity",
            "Upper limb",
            None,
            "53120007"
        ),
        "clavicle": AnatomicalStructure(
            "FMA:13321",
            "UBERON:0001105",
            "Clavicle",
            "Clavicula",
            "upper_extremity",
            "51299004"
        ),
        "scapula": AnatomicalStructure(
            "FMA:13394",
            "UBERON:0006849",
            "Scapula",
            "Shoulder blade",
            "upper_extremity",
            "79601000"
        ),
        "humerus": AnatomicalStructure(
            "FMA:13303",
            "UBERON:0000976",
            "Humerus",
            "Humerus",
            "upper_extremity",
            "85050009"
        ),
        "radius": AnatomicalStructure(
            "FMA:23463",
            "UBERON:0001423",
            "Radius",
            "Radius",
            "upper_extremity",
            "62413002"
        ),
        "ulna": AnatomicalStructure(
            "FMA:23466",
            "UBERON:0001424",
            "Ulna",
            "Ulna",
            "upper_extremity",
            "23416004"
        ),

        # Lower extremity
        "lower_extremity": AnatomicalStructure(
            "FMA:7184",
            "UBERON:0002103",
            "Lower extremity",
            "Lower limb",
            None,
            "61685007"
        ),
        "femur": AnatomicalStructure(
            "FMA:9611",
            "UBERON:0000981",
            "Femur",
            "Femur",
            "lower_extremity",
            "71341001"
        ),
        "tibia": AnatomicalStructure(
            "FMA:24476",
            "UBERON:0000979",
            "Tibia",
            "Tibia",
            "lower_extremity",
            "12611008"
        ),
        "fibula": AnatomicalStructure(
            "FMA:24479",
            "UBERON:0001446",
            "Fibula",
            "Fibula",
            "lower_extremity",
            "87342007"
        ),
    }

    def get_structure(self, structure_name: str) -> Optional[AnatomicalStructure]:
        """Get anatomical structure by name."""
        return self.ANATOMICAL_STRUCTURES.get(structure_name.lower().replace(" ", "_"))

    def get_structure_by_fma(self, fma_id: str) -> Optional[AnatomicalStructure]:
        """Get anatomical structure by FMA ID."""
        for structure in self.ANATOMICAL_STRUCTURES.values():
            if structure.fma_id == fma_id:
                return structure
        return None

    def get_structure_by_uberon(self, uberon_id: str) -> Optional[AnatomicalStructure]:
        """Get anatomical structure by Uberon ID."""
        for structure in self.ANATOMICAL_STRUCTURES.values():
            if structure.uberon_id == uberon_id:
                return structure
        return None

    def get_parent_structure(self, structure_name: str) -> Optional[AnatomicalStructure]:
        """Get parent anatomical structure."""
        structure = self.get_structure(structure_name)
        if structure and structure.parent_structure:
            return self.get_structure(structure.parent_structure)
        return None

    def get_child_structures(self, structure_name: str) -> List[AnatomicalStructure]:
        """Get all child structures of a parent structure."""
        children = []
        for struct in self.ANATOMICAL_STRUCTURES.values():
            if struct.parent_structure == structure_name.lower().replace(" ", "_"):
                children.append(struct)
        return children

    def map_body_region_to_structure(self, body_region: str) -> Optional[AnatomicalStructure]:
        """
        Map general body region to specific anatomical structure.

        Args:
            body_region: General body region (e.g., "head", "chest", "abdomen")

        Returns:
            AnatomicalStructure or None
        """
        region_mapping = {
            "head": "skull",
            "chest": "thorax",
            "abdomen": "abdomen",
            "pelvis": "pelvis",
            "upper_extremity": "upper_extremity",
            "lower_extremity": "lower_extremity",
            "neck": "cervical_vertebra",
            "spine": "vertebral_column",
        }

        mapped_structure = region_mapping.get(body_region.lower())
        if mapped_structure:
            return self.get_structure(mapped_structure)
        return self.get_structure(body_region)

    def get_all_structures(self) -> Dict[str, AnatomicalStructure]:
        """Get all anatomical structures."""
        return self.ANATOMICAL_STRUCTURES.copy()
