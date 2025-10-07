import requests
import threading
import time

# === Global Vector Clocks ===
vector_clocks = {
    "ClientA": {"ClientA": 0, "ClientB": 0, "Server": 0},
    "ClientB": {"ClientA": 0, "ClientB": 0, "Server": 0},
}

# === Helper Functions ===
def merge_clocks(local, remote):
    for k in remote:
        local[k] = max(local.get(k, 0), remote[k])
    return local

def send_request(client_id, operation, payload):
    vector_clocks[client_id][client_id] += 1
    payload["vector_clock"] = vector_clocks[client_id]

    print(f"\n[{client_id}] Sending to {operation}: {payload}")
    res = requests.post(f"http://localhost:8080/{operation}", json=payload)

    if res.status_code == 200:
        data = res.json()
        print(f"[Server Response] {data}")
        vector_clocks[client_id] = merge_clocks(vector_clocks[client_id], data["vector_clock"])
        print(f"[{client_id}] Updated local clock: {vector_clocks[client_id]}")
    else:
        print(f"[{client_id}] Error: {res.status_code}")

# === Thread Actions for Concurrent Simulation ===
def clientA_actions():
    send_request("ClientA", "add", {"x": 2, "y": 2})
    time.sleep(0.5)
    send_request("ClientA", "multiply", {"x": 2, "y": 3})

def clientB_actions():
    time.sleep(0.1)
    send_request("ClientB", "add", {"x": 4, "y": 5})
    send_request("ClientB", "multiply", {"x": 3, "y": 2})

# === Run both clients concurrently ===
t1 = threading.Thread(target=clientA_actions)
t2 = threading.Thread(target=clientB_actions)

t1.start()
t2.start()

t1.join()
t2.join()

# === Final Vector Clocks ===
print("\n=== Final Vector Clocks ===")
print("ClientA:", vector_clocks["ClientA"])
print("ClientB:", vector_clocks["ClientB"])

