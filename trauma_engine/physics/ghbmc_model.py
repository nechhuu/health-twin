"""
GHBMC (Global Human Body Models Consortium) Integration
Enhanced biomechanical modeling for trauma prediction.

The GHBMC provides detailed finite element models of the human body
for improved injury prediction based on age, sex, and anthropometric data.
"""
import numpy as np
from typing import Dict, Any, Tuple
from dataclasses import dataclass


@dataclass
class GHBMCParameters:
    """GHBMC model parameters for different demographics."""
    age: int
    sex: str
    height: float  # cm
    weight: float  # kg
    bone_density: float  # g/cm²


class GHBMCBiomechanicalModel:
    """
    GHBMC-based biomechanical model for trauma injury prediction.

    This is a simplified implementation based on GHBMC principles.
    For production use, integrate with actual GHBMC finite element models.
    """

    # Tissue-specific injury thresholds based on GHBMC validation data
    INJURY_THRESHOLDS = {
        "skull": {
            "fracture_force": {"mean": 4000, "std": 800},  # N
            "fracture_energy": {"mean": 68, "std": 15},  # J
        },
        "brain": {
            "mild_tbi_acceleration": {"mean": 80, "std": 10},  # g
            "severe_tbi_acceleration": {"mean": 200, "std": 30},  # g
            "contusion_pressure": {"mean": 200, "std": 40},  # kPa
        },
        "cervical_spine": {
            "fracture_force_compression": {"mean": 5000, "std": 1000},  # N
            "fracture_moment": {"mean": 60, "std": 12},  # Nm
        },
        "ribs": {
            "fracture_force": {"mean": 1000, "std": 200},  # N per rib
            "fracture_deflection": {"mean": 35, "std": 7},  # mm
        },
        "sternum": {
            "fracture_force": {"mean": 3000, "std": 600},  # N
            "fracture_deflection": {"mean": 45, "std": 9},  # mm
        },
        "liver": {
            "laceration_pressure": {"mean": 30, "std": 6},  # kPa
            "rupture_energy": {"mean": 15, "std": 3},  # J
        },
        "spleen": {
            "laceration_pressure": {"mean": 20, "std": 4},  # kPa
            "rupture_energy": {"mean": 10, "std": 2},  # J
        },
        "kidney": {
            "laceration_pressure": {"mean": 25, "std": 5},  # kPa
        },
        "femur": {
            "fracture_force": {"mean": 4000, "std": 800},  # N
            "fracture_energy": {"mean": 100, "std": 20},  # J
        },
        "tibia": {
            "fracture_force": {"mean": 3500, "std": 700},  # N
        },
        "pelvis": {
            "fracture_force": {"mean": 6000, "std": 1200},  # N
        },
    }

    def __init__(self, params: GHBMCParameters):
        """
        Initialize GHBMC model with patient parameters.

        Args:
            params: Patient anthropometric and demographic data
        """
        self.params = params
        self.age_factor = self._calculate_age_factor()
        self.sex_factor = self._calculate_sex_factor()
        self.bone_strength_factor = self._calculate_bone_strength_factor()

    def _calculate_age_factor(self) -> float:
        """
        Calculate age-dependent strength modification factor.

        Based on biomechanical studies showing bone strength peaks at ~30 years.
        """
        age = self.params.age

        if age < 20:
            # Youth: bones still developing
            return 0.85 + (age / 20) * 0.15
        elif age <= 30:
            # Peak bone strength
            return 1.0
        elif age <= 50:
            # Gradual decline
            return 1.0 - (age - 30) * 0.01
        elif age <= 70:
            # Accelerated decline
            return 0.8 - (age - 50) * 0.015
        else:
            # Elderly: significant osteoporosis risk
            return max(0.5, 0.5 - (age - 70) * 0.01)

    def _calculate_sex_factor(self) -> float:
        """
        Calculate sex-dependent strength factor.

        Males generally have ~20% greater bone strength due to
        larger cross-sectional area and bone mineral density.
        """
        return 1.0 if self.params.sex.lower() == "male" else 0.80

    def _calculate_bone_strength_factor(self) -> float:
        """
        Calculate bone strength factor based on bone density.

        Normal bone density: 1.0-1.2 g/cm²
        Osteopenia: 0.8-1.0 g/cm²
        Osteoporosis: <0.8 g/cm²
        """
        bone_density = self.params.bone_density

        if bone_density >= 1.0:
            return 1.0
        elif bone_density >= 0.8:
            # Osteopenia
            return 0.7 + (bone_density - 0.8) * 1.5
        else:
            # Osteoporosis
            return max(0.5, bone_density / 0.8 * 0.7)

    def get_adjusted_threshold(self, tissue: str, parameter: str) -> Tuple[float, float]:
        """
        Get patient-specific injury threshold.

        Args:
            tissue: Tissue type (e.g., "skull", "femur")
            parameter: Parameter type (e.g., "fracture_force")

        Returns:
            Tuple of (mean, std) for the adjusted threshold
        """
        if tissue not in self.INJURY_THRESHOLDS:
            return (1000.0, 200.0)  # Default

        threshold_data = self.INJURY_THRESHOLDS[tissue].get(parameter)
        if not threshold_data:
            return (1000.0, 200.0)

        base_mean = threshold_data["mean"]
        base_std = threshold_data["std"]

        # Apply patient-specific factors
        adjusted_mean = base_mean * self.age_factor * self.sex_factor * self.bone_strength_factor

        return (adjusted_mean, base_std)

    def predict_injury_probability(
        self,
        tissue: str,
        applied_force: float = None,
        applied_energy: float = None,
        applied_pressure: float = None,
        applied_acceleration: float = None
    ) -> float:
        """
        Predict injury probability based on applied load.

        Uses normal distribution based on GHBMC validation data.

        Args:
            tissue: Tissue type
            applied_force: Applied force in N
            applied_energy: Applied energy in J
            applied_pressure: Applied pressure in kPa
            applied_acceleration: Applied acceleration in g

        Returns:
            Probability of injury (0-1)
        """
        # Determine which threshold to use
        if applied_force is not None:
            threshold_mean, threshold_std = self.get_adjusted_threshold(tissue, "fracture_force")
            applied_value = applied_force
        elif applied_energy is not None:
            threshold_mean, threshold_std = self.get_adjusted_threshold(tissue, "fracture_energy")
            applied_value = applied_energy
        elif applied_pressure is not None:
            threshold_mean, threshold_std = self.get_adjusted_threshold(tissue, "laceration_pressure")
            applied_value = applied_pressure * 1000  # Convert kPa to Pa for calculation
            threshold_mean *= 1000
        elif applied_acceleration is not None:
            threshold_mean, threshold_std = self.get_adjusted_threshold(tissue, "mild_tbi_acceleration")
            applied_value = applied_acceleration
        else:
            return 0.0

        # Calculate probability using cumulative normal distribution
        # P(injury) increases as applied load exceeds threshold
        z_score = (applied_value - threshold_mean) / threshold_std

        # Cumulative distribution function of standard normal
        probability = 0.5 * (1 + np.tanh(z_score / np.sqrt(2)))

        return min(0.95, max(0.01, probability))

    def estimate_ais_severity(self, tissue: str, applied_force: float) -> int:
        """
        Estimate AIS severity based on applied force.

        Args:
            tissue: Tissue type
            applied_force: Applied force in N

        Returns:
            AIS severity (1-6)
        """
        threshold_mean, threshold_std = self.get_adjusted_threshold(tissue, "fracture_force")

        force_ratio = applied_force / threshold_mean

        if force_ratio < 0.5:
            return 1  # Minor
        elif force_ratio < 1.0:
            return 2  # Moderate
        elif force_ratio < 1.5:
            return 3  # Serious
        elif force_ratio < 2.0:
            return 4  # Severe
        elif force_ratio < 3.0:
            return 5  # Critical
        else:
            return 6  # Maximal

    def calculate_thoracic_injury_risk(
        self,
        chest_compression: float,  # mm
        impact_velocity: float,  # m/s
    ) -> Dict[str, Any]:
        """
        Calculate thoracic injury risk using GHBMC chest model.

        Args:
            chest_compression: Chest wall deflection in mm
            impact_velocity: Impact velocity in m/s

        Returns:
            Dictionary with injury predictions
        """
        # Viscous criterion: VC = V(t) * C(t) where V is velocity, C is compression
        vc_max = impact_velocity * (chest_compression / 1000)  # m/s

        # VC thresholds from GHBMC validation
        vc_threshold_ais_2 = 0.5  # m/s
        vc_threshold_ais_3 = 1.0  # m/s
        vc_threshold_ais_4 = 1.3  # m/s

        # Rib fracture risk
        rib_fracture_deflection = 35 * self.bone_strength_factor  # mm
        rib_fracture_prob = self.predict_injury_probability("ribs", applied_force=chest_compression * 50)

        # Lung injury risk
        lung_injury_prob = min(0.9, vc_max / vc_threshold_ais_3)

        results = {
            "viscous_criterion": vc_max,
            "rib_fracture_probability": rib_fracture_prob,
            "lung_injury_probability": lung_injury_prob,
            "estimated_ais": 2 if vc_max < vc_threshold_ais_2 else (
                3 if vc_max < vc_threshold_ais_3 else (
                    4 if vc_max < vc_threshold_ais_4 else 5
                )
            ),
        }

        return results

    def calculate_head_injury_risk(
        self,
        linear_acceleration: float,  # g
        rotational_acceleration: float = None,  # rad/s²
        hic: float = None,  # Head Injury Criterion
    ) -> Dict[str, Any]:
        """
        Calculate head injury risk using GHBMC head model.

        Args:
            linear_acceleration: Peak linear acceleration in g
            rotational_acceleration: Peak rotational acceleration in rad/s²
            hic: Head Injury Criterion value

        Returns:
            Dictionary with injury predictions
        """
        # Skull fracture
        skull_fracture_prob = self.predict_injury_probability(
            "skull",
            applied_acceleration=linear_acceleration
        )

        # Brain injury based on acceleration
        brain_injury_prob = self.predict_injury_probability(
            "brain",
            applied_acceleration=linear_acceleration
        )

        # AIS estimation based on HIC
        if hic:
            if hic < 100:
                ais = 1
            elif hic < 400:
                ais = 2
            elif hic < 700:
                ais = 3
            elif hic < 1000:
                ais = 4
            else:
                ais = 5
        else:
            ais = self.estimate_ais_severity("brain", linear_acceleration * 100)

        results = {
            "skull_fracture_probability": skull_fracture_prob,
            "brain_injury_probability": brain_injury_prob,
            "estimated_ais": ais,
            "concussion_risk": "high" if linear_acceleration > 80 else "moderate" if linear_acceleration > 50 else "low",
        }

        return results
