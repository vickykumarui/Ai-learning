from fastapi import FastAPI
from pydantic import BaseModel
import joblib, pandas as pd

app = FastAPI(title= "Quick Bite ETA")
model = joblib.load("eta_model.pkl")

class Order(BaseModel):
    distance_km: float
    prep_time_min: float
    rider_available: int
    is_raining: int

@app.get("/")
def health():
    return {"status": "App is live"}

@app.post("/predict")
def predict(order: Order):
    X = pd.DataFrame([order.model_dump()])
    eta = round(float(model.predict(X)[0]),4)
    return {"eta_minutes": eta, "message": f"Your food arrives in {eta} min 🍔"}

#sample curl

# curl.exe -X POST http://localhost:8001/predict ` 
# >>   -H "Content-Type: application/json" `
# >>   -d '{"distance_km": 4.5, "prep_time_min": 15, "rider_available": 1, "is_raining": 1}'