from fastapi import FastAPI, Request
import httpx, os

app = FastAPI(title="user-service")
MAIN_APP_URL = os.getenv("MAIN_APP_URL", "http://localhost:5000")

@app.get("/svc/users/ping")
def ping():
    return {"service": "user", "status": "ok"}

@app.post("/svc/users/send")
async def send(event: dict):
    # enrich
    payload = {"source": "user-service", **event}
    async with httpx.AsyncClient(timeout=5.0) as client:
        r = await client.post(f"{MAIN_APP_URL}/api/collect", json=payload)
        return {"forwarded_to": "/api/collect", "status_code": r.status_code}