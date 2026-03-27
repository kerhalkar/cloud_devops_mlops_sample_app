
from fastapi import APIRouter
import joblib
import numpy as np

router = APIRouter(prefix="/predict")

model = joblib.load("app/ml/model.joblib")

@router.get("/")
def predict(age: int):
    pred = model.predict(np.array([[age]]))
    return {"prediction": int(pred[0])}
