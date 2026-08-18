from typing import Annotated
import pandas as pd
from fastapi import FastAPI,Query
from typing import Annotated,Literal
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
import joblib

model = joblib.load("../models/insurance_model.pkl")
app=FastAPI()

class input(BaseModel):
    age:Annotated[int,Field(...,gt=17,lt=65,description="Enter patient age")]
    sex:Annotated[Literal["male","female"],Field(...,description="Enter patient gender")]
    bmi:Annotated[float,Field(...,gt=10,lt=60,description="Enter patient bmi")]
    children:Annotated[int, Field(..., ge=0, le=10, description="Enter patient's children")]
    smoker:Annotated[Literal["yes","no"],Field(...,description="Is patient a smoker?")]
    region:Annotated[Literal["southwest","southeast","northwest","northeast"],Field(...,
                                                                                    description="Patient location")]
@app.post('/predict')
def prediction(Input:input):
    data = pd.DataFrame([Input.model_dump()])
    result = model.predict(data)
    return {"predicted_charges": round(result[0],2)}
   

