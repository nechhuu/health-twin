"""Trauma scenario and analysis endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.db.session import get_db
from app.db.models import Patient, TraumaScenario, ImpactParameters, Complications, AnalysisResult
from app.api.v1.schemas.measurements import (
    TraumaScenarioCreate, TraumaScenarioResponse,
    ImpactParametersCreate, ComplicationsCreate
)
from app.api.v1.schemas.analysis import AnalysisRequest, AnalysisResponse
from trauma_engine.engine import TraumaEngine

router = APIRouter()


@router.post("/scenario", response_model=TraumaScenarioResponse, status_code=201)
async def create_trauma_scenario(
    scenario: TraumaScenarioCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new trauma scenario."""
    # Check patient exists
    result = await db.execute(
        select(Patient).where(Patient.id == scenario.patient_id)
    )
    patient = result.scalar_one_or_none()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Create scenario
    db_scenario = TraumaScenario(**scenario.model_dump())
    db.add(db_scenario)
    await db.commit()
    await db.refresh(db_scenario)

    return db_scenario


@router.post("/impact-parameters/{scenario_id}", status_code=201)
async def submit_impact_parameters(
    scenario_id: int,
    data: ImpactParametersCreate,
    db: AsyncSession = Depends(get_db)
):
    """Submit impact parameters for a trauma scenario."""
    # Check scenario exists
    result = await db.execute(
        select(TraumaScenario).where(TraumaScenario.id == scenario_id)
    )
    scenario = result.scalar_one_or_none()
    if not scenario:
        raise HTTPException(status_code=404, detail="Trauma scenario not found")

    # Check if impact parameters already exist
    result = await db.execute(
        select(ImpactParameters).where(ImpactParameters.trauma_scenario_id == scenario_id)
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Update existing
        for key, value in data.model_dump().items():
            setattr(existing, key, value)
        await db.commit()
        await db.refresh(existing)
        return {"message": "Impact parameters updated", "id": existing.id}
    else:
        # Create new
        impact = ImpactParameters(trauma_scenario_id=scenario_id, **data.model_dump())
        db.add(impact)
        await db.commit()
        await db.refresh(impact)
        return {"message": "Impact parameters created", "id": impact.id}


@router.post("/complications/{scenario_id}", status_code=201)
async def submit_complications(
    scenario_id: int,
    data: ComplicationsCreate,
    db: AsyncSession = Depends(get_db)
):
    """Submit complication factors for a trauma scenario."""
    # Check scenario exists
    result = await db.execute(
        select(TraumaScenario).where(TraumaScenario.id == scenario_id)
    )
    scenario = result.scalar_one_or_none()
    if not scenario:
        raise HTTPException(status_code=404, detail="Trauma scenario not found")

    # Check if complications already exist
    result = await db.execute(
        select(Complications).where(Complications.trauma_scenario_id == scenario_id)
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Update existing
        for key, value in data.model_dump().items():
            setattr(existing, key, value)
        await db.commit()
        await db.refresh(existing)
        return {"message": "Complications data updated", "id": existing.id}
    else:
        # Create new
        complications = Complications(trauma_scenario_id=scenario_id, **data.model_dump())
        db.add(complications)
        await db.commit()
        await db.refresh(complications)
        return {"message": "Complications data created", "id": complications.id}


@router.post("/analyze", status_code=202)
async def analyze_trauma(
    request: AnalysisRequest,
    db: AsyncSession = Depends(get_db)
):
    """Run trauma analysis on a scenario."""
    # Check scenario exists
    result = await db.execute(
        select(TraumaScenario).where(TraumaScenario.id == request.trauma_scenario_id)
    )
    scenario = result.scalar_one_or_none()
    if not scenario:
        raise HTTPException(status_code=404, detail="Trauma scenario not found")

    # Initialize trauma engine and run analysis
    try:
        engine = TraumaEngine()
        analysis_result = await engine.analyze_trauma_scenario(
            trauma_scenario_id=request.trauma_scenario_id,
            db=db
        )

        return {
            "message": "Analysis completed",
            "analysis_id": analysis_result.id,
            "trauma_scenario_id": request.trauma_scenario_id
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/results/{analysis_id}")
async def get_analysis_results(
    analysis_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get complete analysis results."""
    result = await db.execute(
        select(AnalysisResult).where(AnalysisResult.id == analysis_id)
    )
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis results not found")

    return {
        "id": analysis.id,
        "trauma_scenario_id": analysis.trauma_scenario_id,
        "created_at": analysis.created_at,
        "iss_score": analysis.iss_score,
        "survival_probability": analysis.survival_probability,
        "injuries": analysis.injuries,
        "physiology_timeline": analysis.physiology_timeline,
        "complication_risks": analysis.complication_risks,
        "treatment_recommendations": analysis.treatment_recommendations
    }


@router.get("/results/{analysis_id}/injuries")
async def get_injuries(
    analysis_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get injury predictions from analysis."""
    result = await db.execute(
        select(AnalysisResult).where(AnalysisResult.id == analysis_id)
    )
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis results not found")

    return {
        "analysis_id": analysis.id,
        "iss_score": analysis.iss_score,
        "survival_probability": analysis.survival_probability,
        "injuries": analysis.injuries
    }


@router.get("/results/{analysis_id}/physiology")
async def get_physiology(
    analysis_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get physiological timeline from analysis."""
    result = await db.execute(
        select(AnalysisResult).where(AnalysisResult.id == analysis_id)
    )
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis results not found")

    return {
        "analysis_id": analysis.id,
        "physiology_timeline": analysis.physiology_timeline
    }


@router.get("/results/{analysis_id}/treatment")
async def get_treatment(
    analysis_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get treatment recommendations from analysis."""
    result = await db.execute(
        select(AnalysisResult).where(AnalysisResult.id == analysis_id)
    )
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis results not found")

    return {
        "analysis_id": analysis.id,
        "treatment_recommendations": analysis.treatment_recommendations,
        "complication_risks": analysis.complication_risks
    }


@router.get("/scenarios/{patient_id}")
async def list_patient_scenarios(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """List all trauma scenarios for a patient."""
    result = await db.execute(
        select(TraumaScenario).where(TraumaScenario.patient_id == patient_id)
    )
    scenarios = result.scalars().all()

    return scenarios
