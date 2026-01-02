from fastapi import FastAPI
from app.routers import leads

app = FastAPI(title="SkyLeads API")

app.include_router(leads.router)

@app.get("/health")
def health():
    return {"status": "ok"}


