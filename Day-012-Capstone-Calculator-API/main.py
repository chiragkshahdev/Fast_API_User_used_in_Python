from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="Calculator API")

class CalculationRequest(BaseModel):
    num1: float
    num2: float
    operation: str

class CalculationResponse(BaseModel):
    num1: float
    num2: float
    operation: str
    result: float

@app.get("/")
def home():
    return {"message": "Welcome to Calculator API"}

@app.post("/calculate", response_model=CalculationResponse)
def calculate(data: CalculationRequest):
    operation = data.operation.lower()

    if operation == "add":
        result = data.num1 + data.num2
    elif operation == "subtract":
        result = data.num1 - data.num2
    elif operation == "multiply":
        result = data.num1 * data.num2
    elif operation == "divide":
        if data.num2 == 0:
            raise HTTPException(status_code=400, detail="Cannot divide by zero")
        result = data.num1 / data.num2
    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid operation. Use add, subtract, multiply, or divide"
        )

    return {
        "num1": data.num1,
        "num2": data.num2,
        "operation": operation,
        "result": result
    }

@app.get("/calculate", response_model=CalculationResponse)
def calculate_get(
    num1: float = Query(...),
    num2: float = Query(...),
    operation: str = Query(...)
):
    data = CalculationRequest(num1=num1, num2=num2, operation=operation)
    return calculate(data)