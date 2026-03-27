
import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib
import os

os.makedirs("app/ml", exist_ok=True)

data = pd.DataFrame({
    "age": [18,22,25,30,35,40,45,50],
    "target": [0,0,0,1,1,1,1,1]
})

X = data[["age"]]
y = data["target"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "app/ml/model.joblib")
print("Model trained")
