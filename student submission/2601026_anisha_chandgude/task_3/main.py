from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class CalculateInput(BaseModel):
    num1:int
    num2:int

@app.post("/addition")
def add(data:CalculateInput):
    return{
        "addition:":data.num1+data.num2
    }

@app.post("/subtraction")
def sub(data:CalculateInput):
    return{
        "subtraction:":data.num1-data.num2
    }

@app.post("/multiplication")
def mul(data:CalculateInput):
    return{
        "multiplication:":data.num1*data.num2
    }

@app.post("/division")
def div(data:CalculateInput):
    if data.num2 == 0:
        return{

        "Division by zero error"
        }
    else:
        return{
            "division:":data.num1//data.num2
        }