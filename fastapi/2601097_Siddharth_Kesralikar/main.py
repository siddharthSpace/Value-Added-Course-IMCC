from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }

@app.post("/greet")
def test():
    return{
        "message":"health is good!!"
    }

@app.put("/greet")
def test():
    return{
        "message":"this is put request"
    }

@app.post("/greet")
def demo(a:int ,b:int):
    return{
        "result": a+b
    }