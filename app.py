from fastapi import FastAPI, Request
from vector_clock import VectorClock

app = FastAPI()

# Initialize vector clock for server node
SERVER_ID = "Server"
NODES = ["ClientA", "ClientB", "Server"]
vc = VectorClock(SERVER_ID, NODES)

@app.post("/add")
async def add(request: Request):
    data = await request.json()
    x = data.get("x")
    y = data.get("y")
    client_vc = data.get("vector_clock", {})

    # Merge vector clocks
    vc.update(client_vc)
    vc.increment()

    result = x + y
    return {"result": result, "vector_clock": vc.to_dict()}

@app.post("/multiply")
async def multiply(request: Request):
    data = await request.json()
    x = data.get("x")
    y = data.get("y")
    client_vc = data.get("vector_clock", {})

    # Merge vector clocks
    vc.update(client_vc)
    vc.increment()

    result = x * y
    return {"result": result, "vector_clock": vc.to_dict()}

