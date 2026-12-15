from fastapi import FastAPI

app = FastAPI()

@app.get("/addition")
def demo(a:int ,b:int):
    return{
        "result": a+b
    }


@app.post("subtraction")
def demo(a:int ,b:int):
    return{
        "result": a-b
    }

@app.put("/multiplication")
def demo(a:int ,b:int):
    return{
        "result": a*b
    }


@app.post("/division")
def demo(a: int, b: int):
    if b == 0:
        raise HTTPException(
            status_code=400, 
            detail="Division by zero is not allowed."
        )
    
    return {
        "result": a / b
    }