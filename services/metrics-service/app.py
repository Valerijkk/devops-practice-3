from fastapi import FastAPI
import httpx, os, time, socket

app = FastAPI(title="metrics-service")
MAIN_APP_URL = os.getenv("MAIN_APP_URL", "http://localhost:5000")
STARTED = time.time()

@app.get("/svc/metrics/ping")
def ping():
    return {"service": "metrics", "status": "ok"}

@app.post("/svc/metrics/send")
async def send():
    uptime = time.time() - STARTED
    payload = {
        "source": "metrics-service",
        "host": socket.gethostname(),
        "uptime_sec": round(uptime, 2)
    }
    async with httpx.AsyncClient(timeout=5.0) as client:
        r = await client.post(f"{MAIN_APP_URL}/api/collect", json=payload)
        return {"forwarded_to": "/api/collect", "status_code": r.status_code}