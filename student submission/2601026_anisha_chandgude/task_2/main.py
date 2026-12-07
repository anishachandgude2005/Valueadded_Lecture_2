from fastapi import FastAPI

app=FastAPI()

@app.post("/addition")
def add(num1:int,num2:int):
    return{
        "addition:":num1+num2
    }

@app.post("/subtraction")
def sub(num1:int,num2:int):
    return{
        "subtraction:":num1-num2
    }

@app.post("/multiplication")
def mul(num1:int,num2:int):
    return{
        "multiplication:":num1*num2
    }

@app.post("/division")
def div(num1:int,num2:int):
    if num2 == 0:
        return{

        "Division by zero error"
        }
    else:
        return{
            "division:":num1//num2
        }