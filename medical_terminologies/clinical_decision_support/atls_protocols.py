"""
ATLS (Advanced Trauma Life Support) Clinical Decision Support Protocols
Provides evidence-based trauma management guidelines.
"""
from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum


class TraumaPriority(str, Enum):
    """Trauma treatment priority levels."""
    IMMEDIATE = "IMMEDIATE"  # Life-threatening, immediate intervention
    URGENT = "URGENT"  # Serious, intervention within minutes
    DELAYED = "DELAYED"  # Can wait hours
    EXPECTANT = "EXPECTANT"  # Salvage unlikely


@dataclass
class ATLSIntervention:
    """ATLS intervention recommendation."""
    category: str
    intervention: str
    indication: str
    priority: TraumaPriority
    sequence: int  # Order in ATLS protocol
    equipment_needed: List[str]
    contraindications: List[str]


class ATLSProtocols:
    """
    ATLS Primary and Secondary Survey Protocols.

    Based on American College of Surgeons ATLS guidelines.
    """

    # Primary Survey (ABCDE)
    PRIMARY_SURVEY = {
        "A_airway": [
            ATLSIntervention(
                category="Airway Management",
                intervention="Assess airway patency",
                indication="All trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=1,
                equipment_needed=["Suction", "Oxygen"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Airway Management",
                intervention="Jaw thrust / chin lift",
                indication="Unconscious patient or airway obstruction",
                priority=TraumaPriority.IMMEDIATE,
                sequence=2,
                equipment_needed=[],
                contraindications=["C-spine injury (use jaw thrust only)"]
            ),
            ATLSIntervention(
                category="Airway Management",
                intervention="Oropharyngeal/nasopharyngeal airway",
                indication="Decreased level of consciousness",
                priority=TraumaPriority.IMMEDIATE,
                sequence=3,
                equipment_needed=["Oropharyngeal airway", "Nasopharyngeal airway"],
                contraindications=["Gag reflex (OPA)", "Skull base fracture (NPA)"]
            ),
            ATLSIntervention(
                category="Airway Management",
                intervention="Rapid sequence intubation",
                indication="GCS ≤8, severe facial trauma, airway burns",
                priority=TraumaPriority.IMMEDIATE,
                sequence=4,
                equipment_needed=["Laryngoscope", "ET tube", "Sedation", "Paralytic"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Airway Management",
                intervention="Surgical airway (cricothyroidotomy)",
                indication="Failed intubation, severe facial trauma",
                priority=TraumaPriority.IMMEDIATE,
                sequence=5,
                equipment_needed=["Scalpel", "Cric kit"],
                contraindications=["Age <12 years (consider needle cric)"]
            ),
        ],

        "B_breathing": [
            ATLSIntervention(
                category="Breathing",
                intervention="Assess respiratory effort",
                indication="All trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=6,
                equipment_needed=["Pulse oximeter"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Breathing",
                intervention="Supplemental oxygen",
                indication="All major trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=7,
                equipment_needed=["Oxygen", "Mask or nasal cannula"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Breathing",
                intervention="Needle decompression",
                indication="Tension pneumothorax (clinical diagnosis)",
                priority=TraumaPriority.IMMEDIATE,
                sequence=8,
                equipment_needed=["14-16G needle", "Catheter"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Breathing",
                intervention="Chest tube insertion",
                indication="Pneumothorax, hemothorax",
                priority=TraumaPriority.URGENT,
                sequence=9,
                equipment_needed=["Chest tube", "Drainage system"],
                contraindications=[]
            ),
        ],

        "C_circulation": [
            ATLSIntervention(
                category="Circulation",
                intervention="Control external hemorrhage",
                indication="Visible bleeding",
                priority=TraumaPriority.IMMEDIATE,
                sequence=10,
                equipment_needed=["Gauze", "Tourniquet", "Hemostatic agents"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Circulation",
                intervention="Establish IV access (2 large-bore IVs)",
                indication="All major trauma",
                priority=TraumaPriority.IMMEDIATE,
                sequence=11,
                equipment_needed=["18G or 16G IV catheters"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Circulation",
                intervention="Fluid resuscitation (crystalloid)",
                indication="Hypotension, signs of shock",
                priority=TraumaPriority.IMMEDIATE,
                sequence=12,
                equipment_needed=["Normal saline or Lactated Ringer's"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Circulation",
                intervention="Tranexamic acid administration",
                indication="Hemorrhage within 3 hours of injury",
                priority=TraumaPriority.IMMEDIATE,
                sequence=13,
                equipment_needed=["Tranexamic acid 1g"],
                contraindications=[">3 hours from injury"]
            ),
            ATLSIntervention(
                category="Circulation",
                intervention="Massive transfusion protocol",
                indication="Severe hemorrhage, ongoing transfusion needs",
                priority=TraumaPriority.IMMEDIATE,
                sequence=14,
                equipment_needed=["PRBCs", "FFP", "Platelets (1:1:1 ratio)"],
                contraindications=[]
            ),
        ],

        "D_disability": [
            ATLSIntervention(
                category="Neurological Assessment",
                intervention="Glasgow Coma Scale assessment",
                indication="All trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=15,
                equipment_needed=[],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Neurological Assessment",
                intervention="Pupil assessment",
                indication="Head trauma, decreased GCS",
                priority=TraumaPriority.IMMEDIATE,
                sequence=16,
                equipment_needed=["Penlight"],
                contraindications=[]
            ),
        ],

        "E_exposure": [
            ATLSIntervention(
                category="Exposure/Environmental",
                intervention="Complete patient exposure",
                indication="All trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=17,
                equipment_needed=["Trauma shears"],
                contraindications=[]
            ),
            ATLSIntervention(
                category="Exposure/Environmental",
                intervention="Prevent hypothermia",
                indication="All trauma patients",
                priority=TraumaPriority.IMMEDIATE,
                sequence=18,
                equipment_needed=["Warm blankets", "Warmed IV fluids"],
                contraindications=[]
            ),
        ],
    }

    # Shock classification and management
    SHOCK_MANAGEMENT = {
        "Class_I": {
            "blood_loss": "<750 mL (<15%)",
            "heart_rate": "<100",
            "bp": "Normal",
            "rr": "14-20",
            "mental_status": "Slightly anxious",
            "management": ["Crystalloid fluids", "Monitor"],
        },
        "Class_II": {
            "blood_loss": "750-1500 mL (15-30%)",
            "heart_rate": "100-120",
            "bp": "Normal",
            "rr": "20-30",
            "mental_status": "Mildly anxious",
            "management": ["Crystalloid fluids", "Type and crossmatch", "Consider blood"],
        },
        "Class_III": {
            "blood_loss": "1500-2000 mL (30-40%)",
            "heart_rate": "120-140",
            "bp": "Decreased",
            "rr": "30-40",
            "mental_status": "Anxious, confused",
            "management": ["Crystalloid + blood products", "Activate MTP", "Urgent surgery"],
        },
        "Class_IV": {
            "blood_loss": ">2000 mL (>40%)",
            "heart_rate": ">140",
            "bp": "Severely decreased",
            "rr": ">35",
            "mental_status": "Confused, lethargic",
            "management": ["Massive transfusion protocol", "Immediate surgery", "Vasopressors if needed"],
        },
    }

    def get_primary_survey_interventions(self) -> List[ATLSIntervention]:
        """Get all primary survey interventions in sequence."""
        all_interventions = []
        for category in ["A_airway", "B_breathing", "C_circulation", "D_disability", "E_exposure"]:
            all_interventions.extend(self.PRIMARY_SURVEY[category])
        return sorted(all_interventions, key=lambda x: x.sequence)

    def get_airway_interventions(self, gcs: int, facial_trauma: bool) -> List[ATLSIntervention]:
        """Get appropriate airway interventions based on patient status."""
        interventions = []

        if gcs <= 8:
            # Definitive airway needed
            interventions.append(self.PRIMARY_SURVEY["A_airway"][3])  # RSI
            if facial_trauma:
                interventions.append(self.PRIMARY_SURVEY["A_airway"][4])  # Surgical airway
        elif gcs < 15:
            # Simple airway adjunct
            interventions.append(self.PRIMARY_SURVEY["A_airway"][2])  # OPA/NPA

        return interventions

    def classify_shock(self, hr: int, bp_systolic: int, estimated_blood_loss: float) -> Dict[str, Any]:
        """
        Classify hemorrhagic shock based on vital signs.

        Args:
            hr: Heart rate
            bp_systolic: Systolic blood pressure
            estimated_blood_loss: Estimated blood loss in mL

        Returns:
            Shock classification and management
        """
        if estimated_blood_loss > 2000:
            return {"class": "Class IV", **self.SHOCK_MANAGEMENT["Class_IV"]}
        elif estimated_blood_loss > 1500:
            return {"class": "Class III", **self.SHOCK_MANAGEMENT["Class_III"]}
        elif estimated_blood_loss > 750:
            return {"class": "Class II", **self.SHOCK_MANAGEMENT["Class_II"]}
        else:
            return {"class": "Class I", **self.SHOCK_MANAGEMENT["Class_I"]}

    def get_trauma_bay_checklist(self) -> List[str]:
        """Get ATLS trauma bay activation checklist."""
        return [
            "Trauma team activation",
            "Airway equipment ready (intubation tray, surgical airway)",
            "2 large-bore IV access",
            "Monitors connected (ECG, SpO2, BP)",
            "Blood products on standby",
            "Rapid infuser available",
            "Ultrasound (FAST exam) ready",
            "Radiology notified",
            "Operating room on standby",
            "C-spine immobilization",
            "Warming equipment ready",
        ]

    def get_imaging_priorities(self, iss_score: int, mechanism: str) -> List[str]:
        """
        Get imaging priorities based on injury severity and mechanism.

        Args:
            iss_score: Injury Severity Score
            mechanism: Mechanism of injury

        Returns:
            List of recommended imaging studies
        """
        imaging = []

        if iss_score >= 15:
            # Major trauma
            imaging.extend([
                "FAST exam (immediate bedside)",
                "Chest X-ray (portable)",
                "Pelvic X-ray",
                "C-spine CT",
                "Head CT",
                "CT chest/abdomen/pelvis with contrast",
            ])
        else:
            # Moderate trauma
            imaging.extend([
                "FAST exam",
                "Focused imaging based on clinical findings",
            ])

        return imaging
