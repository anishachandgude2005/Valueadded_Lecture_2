from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
app=FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"])


class CalculateInput(BaseModel):
    num1:int
    num2:int

@app.post("/addition")
def add(data:CalculateInput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/subtraction")
def sub(data:CalculateInput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/multiplication")
def mul(data:CalculateInput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/division")
def div(data:CalculateInput):
    if data.num2 == 0:
        return{

        "result":"Division by zero error"
        }
    else:
        return{
            "result":data.num1/data.num2
        }