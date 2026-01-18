"""Parser for LLM responses."""
from typing import Dict, Any, List
from app.api.v1.schemas.analysis import (
    InjuryPrediction,
    PhysiologyTimepoint,
    ComplicationRisk,
    TreatmentRecommendation
)


class ResponseParser:
    """Parse and validate LLM responses."""

    @staticmethod
    def parse_injuries(injuries_data: List[Dict[str, Any]]) -> List[InjuryPrediction]:
        """Parse injury predictions from LLM response."""
        injuries = []
        for injury in injuries_data:
            try:
                injuries.append(InjuryPrediction(**injury))
            except Exception as e:
                print(f"Warning: Failed to parse injury: {e}")
                continue
        return injuries

    @staticmethod
    def parse_physiology_timeline(timeline_data: List[Dict[str, Any]]) -> List[PhysiologyTimepoint]:
        """Parse physiology timeline from LLM response."""
        timeline = []
        for timepoint in timeline_data:
            try:
                timeline.append(PhysiologyTimepoint(**timepoint))
            except Exception as e:
                print(f"Warning: Failed to parse timepoint: {e}")
                continue
        return timeline

    @staticmethod
    def parse_complications(complications_data: List[Dict[str, Any]]) -> List[ComplicationRisk]:
        """Parse complication risks from LLM response."""
        complications = []
        for comp in complications_data:
            try:
                complications.append(ComplicationRisk(**comp))
            except Exception as e:
                print(f"Warning: Failed to parse complication: {e}")
                continue
        return complications

    @staticmethod
    def parse_treatment(treatment_data: List[Dict[str, Any]]) -> List[TreatmentRecommendation]:
        """Parse treatment recommendations from LLM response."""
        treatments = []
        for treatment in treatment_data:
            try:
                treatments.append(TreatmentRecommendation(**treatment))
            except Exception as e:
                print(f"Warning: Failed to parse treatment: {e}")
                continue
        return treatments

    @classmethod
    def parse_full_response(cls, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse complete LLM response into structured format.

        Args:
            response: Raw LLM response dictionary

        Returns:
            Dictionary with parsed and validated data
        """
        return {
            "iss_score": response.get("iss_score", 0),
            "survival_probability": response.get("survival_probability", 0.5),
            "injuries": cls.parse_injuries(response.get("injuries", [])),
            "physiology_timeline": cls.parse_physiology_timeline(response.get("physiology_timeline", [])),
            "complications": cls.parse_complications(response.get("complications", [])),
            "treatment": cls.parse_treatment(response.get("treatment", []))
        }
