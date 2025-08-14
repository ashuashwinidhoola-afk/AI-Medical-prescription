from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="AI Medical Prescription Verification")

class Patient(BaseModel):
    age: int
    weight: float | None = None

class Medication(BaseModel):
    drug: str
    dose: float
    unit: str
    frequency: str

class VerificationRequest(BaseModel):
    patient: Patient
    meds: List[Medication]

@app.get("/")
def health_check():
    return {"status": "running"}

@app.post("/verify")
def verify_prescription(data: VerificationRequest):
    # Placeholder logic
    return {
        "interactions": [],
        "dosage_alerts": [],
        "alternatives": []
    }
