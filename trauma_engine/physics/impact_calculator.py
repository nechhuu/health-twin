"""Physics calculations for trauma impact analysis."""
import numpy as np
from typing import Dict, Any


class ImpactCalculator:
    """Calculate physics values for trauma scenarios."""

    @staticmethod
    def calculate_impact_energy(mass: float, velocity: float) -> float:
        """
        Calculate kinetic energy of impact.

        E = 0.5 * m * v²

        Args:
            mass: Object mass in kg
            velocity: Impact velocity in m/s

        Returns:
            Energy in Joules
        """
        return 0.5 * mass * (velocity ** 2)

    @staticmethod
    def calculate_pressure(force: float, area: float) -> float:
        """
        Calculate impact pressure.

        P = F / A

        Args:
            force: Impact force in Newtons
            area: Contact area in cm²

        Returns:
            Pressure in MPa
        """
        # Convert area from cm² to m²
        area_m2 = area / 10000.0
        # Calculate pressure in Pa, then convert to MPa
        pressure_pa = force / area_m2
        return pressure_pa / 1e6

    @staticmethod
    def calculate_momentum(mass: float, velocity: float) -> float:
        """
        Calculate momentum.

        p = m * v

        Args:
            mass: Object mass in kg
            velocity: Impact velocity in m/s

        Returns:
            Momentum in kg·m/s
        """
        return mass * velocity

    @staticmethod
    def calculate_force_from_deceleration(
        mass: float,
        velocity: float,
        stopping_distance: float
    ) -> float:
        """
        Calculate average force during impact using work-energy theorem.

        F = (m * v²) / (2 * d)

        Args:
            mass: Object mass in kg
            velocity: Initial velocity in m/s
            stopping_distance: Deformation distance in meters

        Returns:
            Average force in Newtons
        """
        if stopping_distance <= 0:
            stopping_distance = 0.01  # Minimum 1cm deformation

        return (mass * velocity ** 2) / (2 * stopping_distance)

    @staticmethod
    def estimate_bone_fracture_probability(pressure: float, bone_type: str = "long") -> float:
        """
        Estimate bone fracture probability based on impact pressure.

        Fracture thresholds (approximate):
        - Long bones (femur, tibia): 150-200 MPa
        - Ribs: 50-100 MPa
        - Skull: 70-140 MPa
        - Vertebrae: 80-120 MPa

        Args:
            pressure: Impact pressure in MPa
            bone_type: Type of bone (long, rib, skull, vertebrae)

        Returns:
            Probability of fracture (0-1)
        """
        thresholds = {
            "long": {"low": 100, "high": 200},
            "rib": {"low": 30, "high": 100},
            "skull": {"low": 50, "high": 140},
            "vertebrae": {"low": 60, "high": 120}
        }

        threshold = thresholds.get(bone_type, {"low": 100, "high": 200})

        if pressure < threshold["low"]:
            # Below threshold - low probability
            return min(0.1, pressure / threshold["low"] * 0.1)
        elif pressure > threshold["high"]:
            # Above high threshold - very high probability
            return min(0.95, 0.5 + (pressure - threshold["high"]) / threshold["high"] * 0.45)
        else:
            # Between thresholds - linear probability increase
            return 0.1 + (pressure - threshold["low"]) / (threshold["high"] - threshold["low"]) * 0.4

    @staticmethod
    def calculate_head_injury_criterion(acceleration_g: float, duration_ms: float) -> float:
        """
        Calculate Head Injury Criterion (HIC).

        Simplified HIC = a^2.5 * t

        Args:
            acceleration_g: Peak acceleration in g's
            duration_ms: Impact duration in milliseconds

        Returns:
            HIC value
        """
        duration_s = duration_ms / 1000.0
        return (acceleration_g ** 2.5) * duration_s

    @staticmethod
    def estimate_stopping_distance(surface_type: str, velocity: float) -> float:
        """
        Estimate stopping distance based on surface type and velocity.

        Args:
            surface_type: Type of surface (hard, soft, sharp, etc.)
            velocity: Impact velocity in m/s

        Returns:
            Estimated stopping distance in meters
        """
        # Deformation coefficients (rough estimates)
        coefficients = {
            "hard": 0.005,  # Concrete, steel
            "soft": 0.05,   # Padding, cushion
            "sharp": 0.001, # Penetrating object
            "medium": 0.02  # Wood, plastic
        }

        coeff = coefficients.get(surface_type.lower(), 0.02)

        # Estimate based on velocity and surface compliance
        # Higher velocities cause more deformation
        return coeff * (1 + velocity / 10)

    def calculate_all_physics(self, impact_params: Dict[str, Any]) -> Dict[str, float]:
        """
        Calculate all physics values for an impact scenario.

        Args:
            impact_params: Dictionary with impact parameters

        Returns:
            Dictionary with calculated physics values
        """
        mass = impact_params.get("object_mass", 0)
        velocity = impact_params.get("velocity", 0)
        force = impact_params.get("force", 0)
        area = impact_params.get("contact_area", 1)
        surface_type = impact_params.get("surface_type", "medium")

        # Calculate impact energy
        energy = self.calculate_impact_energy(mass, velocity)

        # Calculate pressure
        pressure = self.calculate_pressure(force, area)

        # Calculate momentum
        momentum = self.calculate_momentum(mass, velocity)

        # Estimate stopping distance
        stopping_distance = self.estimate_stopping_distance(surface_type, velocity)

        # Calculate average force if not provided
        if force == 0 and mass > 0 and velocity > 0:
            force = self.calculate_force_from_deceleration(mass, velocity, stopping_distance)
            pressure = self.calculate_pressure(force, area)

        return {
            "impact_energy": round(energy, 2),
            "impact_pressure": round(pressure, 2),
            "momentum": round(momentum, 2),
            "stopping_distance": round(stopping_distance, 4),
            "average_force": round(force, 2)
        }
