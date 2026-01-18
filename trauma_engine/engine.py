"""Main trauma analysis engine orchestrator."""
from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import json

from app.db.models import (
    Patient, Anthropometric, Physiological, Anatomical,
    TraumaScenario, ImpactParameters, Complications, AnalysisResult
)
from trauma_engine.physics.impact_calculator import ImpactCalculator
from trauma_engine.physics.ghbmc_model import GHBMCBiomechanicalModel, GHBMCParameters
from trauma_engine.llm.client import LLMClient
from trauma_engine.llm.prompts import TraumaPrompts
from trauma_engine.llm.parser import ResponseParser


class TraumaEngine:
    """Main orchestrator for trauma analysis."""

    def __init__(self):
        """Initialize trauma engine."""
        self.physics_calculator = ImpactCalculator()
        self.llm_client = LLMClient()
        self.prompt_builder = TraumaPrompts()
        self.parser = ResponseParser()

    async def analyze_trauma_scenario(
        self,
        trauma_scenario_id: int,
        db: AsyncSession
    ) -> AnalysisResult:
        """
        Run complete trauma analysis for a scenario.

        Args:
            trauma_scenario_id: ID of the trauma scenario to analyze
            db: Database session

        Returns:
            AnalysisResult object with complete analysis
        """
        # 1. Load trauma scenario and all related data
        scenario_data = await self._load_scenario_data(trauma_scenario_id, db)

        # 2. Calculate physics
        physics = self.physics_calculator.calculate_all_physics(
            scenario_data['impact_parameters']
        )

        # 3. Build prompt
        prompt = self.prompt_builder.build_trauma_analysis_prompt(
            patient_data=scenario_data['patient'],
            trauma_params=scenario_data['trauma'],
            physics_calculations=physics
        )

        # 4. Call LLM
        llm_response = await self.llm_client.analyze_trauma(prompt)

        # 5. Parse response
        parsed_results = self.parser.parse_full_response(llm_response)

        # 6. Save results to database
        analysis_result = await self._save_analysis_result(
            trauma_scenario_id=trauma_scenario_id,
            parsed_results=parsed_results,
            raw_response=llm_response,
            db=db
        )

        return analysis_result

    async def _load_scenario_data(
        self,
        trauma_scenario_id: int,
        db: AsyncSession
    ) -> Dict[str, Any]:
        """
        Load all data needed for analysis.

        Args:
            trauma_scenario_id: Trauma scenario ID
            db: Database session

        Returns:
            Dictionary with all scenario data
        """
        # Load trauma scenario
        result = await db.execute(
            select(TraumaScenario).where(TraumaScenario.id == trauma_scenario_id)
        )
        scenario = result.scalar_one_or_none()
        if not scenario:
            raise ValueError(f"Trauma scenario {trauma_scenario_id} not found")

        # Load patient
        result = await db.execute(
            select(Patient).where(Patient.id == scenario.patient_id)
        )
        patient = result.scalar_one_or_none()

        # Load measurements
        result = await db.execute(
            select(Anthropometric).where(Anthropometric.patient_id == patient.id)
        )
        anthropometric = result.scalar_one_or_none()

        result = await db.execute(
            select(Physiological).where(Physiological.patient_id == patient.id)
        )
        physiological = result.scalar_one_or_none()

        result = await db.execute(
            select(Anatomical).where(Anatomical.patient_id == patient.id)
        )
        anatomical = result.scalar_one_or_none()

        # Load impact parameters
        result = await db.execute(
            select(ImpactParameters).where(ImpactParameters.trauma_scenario_id == scenario.id)
        )
        impact = result.scalar_one_or_none()

        # Load complications
        result = await db.execute(
            select(Complications).where(Complications.trauma_scenario_id == scenario.id)
        )
        complications = result.scalar_one_or_none()

        # Build data dictionary
        return {
            'patient': {
                'anthropometric': {
                    'age': anthropometric.age if anthropometric else None,
                    'sex': anthropometric.sex if anthropometric else None,
                    'height': anthropometric.height if anthropometric else None,
                    'weight': anthropometric.weight if anthropometric else None,
                    'bmi': anthropometric.bmi if anthropometric else None,
                    'limb_length': anthropometric.limb_length if anthropometric else None,
                    'chest_circumference': anthropometric.chest_circumference if anthropometric else None,
                    'abdominal_circumference': anthropometric.abdominal_circumference if anthropometric else None,
                    'lung_volume': anthropometric.lung_volume if anthropometric else None,
                    'bone_density': anthropometric.bone_density if anthropometric else None,
                },
                'physiological': {
                    'heart_rate': physiological.heart_rate if physiological else None,
                    'bp_systolic': physiological.bp_systolic if physiological else None,
                    'bp_diastolic': physiological.bp_diastolic if physiological else None,
                    'map': physiological.map if physiological else None,
                    'respiratory_rate': physiological.respiratory_rate if physiological else None,
                    'spo2': physiological.spo2 if physiological else None,
                    'temperature': physiological.temperature if physiological else None,
                    'blood_ph': physiological.blood_ph if physiological else None,
                    'hemoglobin': physiological.hemoglobin if physiological else None,
                    'glucose': physiological.glucose if physiological else None,
                },
                'anatomical': {
                    'liver_size': anatomical.liver_size if anatomical else None,
                    'spleen_size': anatomical.spleen_size if anatomical else None,
                    'kidney_size': anatomical.kidney_size if anatomical else None,
                    'heart_size': anatomical.heart_size if anatomical else None,
                    'lung_size': anatomical.lung_size if anatomical else None,
                    'bone_thickness': anatomical.bone_thickness if anatomical else None,
                    'muscle_mass': anatomical.muscle_mass if anatomical else None,
                    'joint_strength': anatomical.joint_strength if anatomical else None,
                    'brain_volume': anatomical.brain_volume if anatomical else None,
                    'skull_thickness': anatomical.skull_thickness if anatomical else None,
                }
            },
            'trauma': {
                'scenario_type': scenario.scenario_type,
                'description': scenario.description,
                'impact': {
                    'force': impact.force if impact else 0,
                    'direction': impact.direction if impact else '',
                    'application_point': impact.application_point if impact else '',
                    'object_mass': impact.object_mass if impact else 0,
                    'velocity': impact.velocity if impact else 0,
                    'collision_angle': impact.collision_angle if impact else 0,
                    'contact_area': impact.contact_area if impact else 1,
                    'surface_type': impact.surface_type if impact else 'medium',
                },
                'complications': {
                    'pain_level': complications.pain_level if complications else 0,
                    'shock_risk': complications.shock_risk if complications else 0,
                    'bleeding_probability': complications.bleeding_probability if complications else 0,
                    'organ_compression_risk': complications.organ_compression_risk if complications else 0,
                    'cardiac_arrest_risk': complications.cardiac_arrest_risk if complications else 0,
                    'respiratory_failure_risk': complications.respiratory_failure_risk if complications else 0,
                    'anesthetic_concentration': complications.anesthetic_concentration if complications else 0,
                    'opioid_concentration': complications.opioid_concentration if complications else 0,
                    'anticoagulant_concentration': complications.anticoagulant_concentration if complications else 0,
                    'antibiotic_concentration': complications.antibiotic_concentration if complications else 0,
                }
            },
            'impact_parameters': {
                'object_mass': impact.object_mass if impact else 0,
                'velocity': impact.velocity if impact else 0,
                'force': impact.force if impact else 0,
                'contact_area': impact.contact_area if impact else 1,
                'surface_type': impact.surface_type if impact else 'medium',
            }
        }

    async def _save_analysis_result(
        self,
        trauma_scenario_id: int,
        parsed_results: Dict[str, Any],
        raw_response: Dict[str, Any],
        db: AsyncSession
    ) -> AnalysisResult:
        """
        Save analysis results to database.

        Args:
            trauma_scenario_id: Trauma scenario ID
            parsed_results: Parsed analysis results
            raw_response: Raw LLM response
            db: Database session

        Returns:
            Created AnalysisResult object
        """
        # Convert Pydantic models to dicts for JSON storage
        injuries_json = [inj.model_dump() for inj in parsed_results['injuries']]
        physiology_json = [tp.model_dump() for tp in parsed_results['physiology_timeline']]
        complications_json = [comp.model_dump() for comp in parsed_results['complications']]
        treatment_json = [tr.model_dump() for tr in parsed_results['treatment']]

        # Create analysis result
        analysis = AnalysisResult(
            trauma_scenario_id=trauma_scenario_id,
            iss_score=parsed_results['iss_score'],
            survival_probability=parsed_results['survival_probability'],
            injuries=injuries_json,
            physiology_timeline=physiology_json,
            complication_risks=complications_json,
            treatment_recommendations=treatment_json,
            llm_response=json.dumps(raw_response)
        )

        db.add(analysis)
        await db.commit()
        await db.refresh(analysis)

        return analysis
