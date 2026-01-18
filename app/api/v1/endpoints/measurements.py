"""Measurement submission endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.db.models import Patient, Anthropometric, Physiological, Anatomical
from app.api.v1.schemas.measurements import (
    AnthropometricCreate, PhysiologicalCreate, AnatomicalCreate
)

router = APIRouter()


@router.post("/anthropometric/{patient_id}", status_code=201)
async def submit_anthropometric(
    patient_id: int,
    data: AnthropometricCreate,
    db: AsyncSession = Depends(get_db)
):
    """Submit anthropometric measurements for a patient."""
    # Check patient exists
    result = await db.execute(
        select(Patient).where(Patient.id == patient_id)
    )
    patient = result.scalar_one_or_none()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Check if measurements already exist
    result = await db.execute(
        select(Anthropometric).where(Anthropometric.patient_id == patient_id)
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Update existing
        for key, value in data.model_dump().items():
            setattr(existing, key, value)
        await db.commit()
        await db.refresh(existing)
        return {"message": "Anthropometric data updated", "id": existing.id}
    else:
        # Create new
        measurements = Anthropometric(patient_id=patient_id, **data.model_dump())
        db.add(measurements)
        await db.commit()
        await db.refresh(measurements)
        return {"message": "Anthropometric data created", "id": measurements.id}


@router.post("/physiological/{patient_id}", status_code=201)
async def submit_physiological(
    patient_id: int,
    data: PhysiologicalCreate,
    db: AsyncSession = Depends(get_db)
):
    """Submit physiological measurements for a patient."""
    # Check patient exists
    result = await db.execute(
        select(Patient).where(Patient.id == patient_id)
    )
    patient = result.scalar_one_or_none()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Check if measurements already exist
    result = await db.execute(
        select(Physiological).where(Physiological.patient_id == patient_id)
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Update existing
        for key, value in data.model_dump().items():
            setattr(existing, key, value)
        await db.commit()
        await db.refresh(existing)
        return {"message": "Physiological data updated", "id": existing.id}
    else:
        # Create new
        measurements = Physiological(patient_id=patient_id, **data.model_dump())
        db.add(measurements)
        await db.commit()
        await db.refresh(measurements)
        return {"message": "Physiological data created", "id": measurements.id}


@router.post("/anatomical/{patient_id}", status_code=201)
async def submit_anatomical(
    patient_id: int,
    data: AnatomicalCreate,
    db: AsyncSession = Depends(get_db)
):
    """Submit anatomical measurements for a patient."""
    # Check patient exists
    result = await db.execute(
        select(Patient).where(Patient.id == patient_id)
    )
    patient = result.scalar_one_or_none()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Check if measurements already exist
    result = await db.execute(
        select(Anatomical).where(Anatomical.patient_id == patient_id)
    )
    existing = result.scalar_one_or_none()

    if existing:
        # Update existing
        for key, value in data.model_dump().items():
            setattr(existing, key, value)
        await db.commit()
        await db.refresh(existing)
        return {"message": "Anatomical data updated", "id": existing.id}
    else:
        # Create new
        measurements = Anatomical(patient_id=patient_id, **data.model_dump())
        db.add(measurements)
        await db.commit()
        await db.refresh(measurements)
        return {"message": "Anatomical data created", "id": measurements.id}


@router.get("/anthropometric/{patient_id}")
async def get_anthropometric(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get anthropometric measurements for a patient."""
    result = await db.execute(
        select(Anthropometric).where(Anthropometric.patient_id == patient_id)
    )
    data = result.scalar_one_or_none()

    if not data:
        raise HTTPException(status_code=404, detail="Anthropometric data not found")

    return data


@router.get("/physiological/{patient_id}")
async def get_physiological(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get physiological measurements for a patient."""
    result = await db.execute(
        select(Physiological).where(Physiological.patient_id == patient_id)
    )
    data = result.scalar_one_or_none()

    if not data:
        raise HTTPException(status_code=404, detail="Physiological data not found")

    return data


@router.get("/anatomical/{patient_id}")
async def get_anatomical(
    patient_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get anatomical measurements for a patient."""
    result = await db.execute(
        select(Anatomical).where(Anatomical.patient_id == patient_id)
    )
    data = result.scalar_one_or_none()

    if not data:
        raise HTTPException(status_code=404, detail="Anatomical data not found")

    return data
