from fastapi import FastAPI
from pydantic import BaseModel
import math

app = FastAPI()

class PatientVitals(BaseModel):
    knochendichte_t_score: float
    alter: int
    aktivitaets_level: str
    acetabulum_messung_mm: float
    femur_kanal_messung_mm: float

def mock_model(patient: PatientVitals) -> dict:
    """
    Diese Funktion simuliert das "Model", das Vitaldaten in Produktanforderungen übersetzt.
    Logik basiert auf medizinischen First-Principles.
    """
    
    # Entscheidung 1: Produkttyp basierend auf Knochendichte & Alter
    if patient.knochendichte_t_score <= -2.5:
        produkt_typ = "Zementiert" # Osteoporose Indikation
    elif patient.alter < 60 and patient.aktivitaets_level == "Hoch":
        produkt_typ = "Kurzschaft" # Knochensparend für Jüngere
    else:
        produkt_typ = "Zementfrei" # Standard
        
    # Entscheidung 2: Größe (Aufrunden auf nächste gängige Größe)
    # Wenn Messung 55.8 -> Suche 56 oder größer
    ziel_cup = math.ceil(patient.acetabulum_messung_mm)
    # Sicherstellen, dass wir gerade Zahlen treffen, falls Lagerbestand meist gerade ist (Heuristik)
    if ziel_cup % 2 != 0: 
        ziel_cup += 1
        
    ziel_schaft = math.floor(patient.femur_kanal_messung_mm)

    return {
        "required_type": produkt_typ,
        "min_cup_size": ziel_cup,
        "target_shaft_dia": ziel_schaft
    }



@app.post("/predict")
def predict_product_requirements(patient: PatientVitals):
    return mock_model(patient)
