from fastapi import FastAPI
from app.api.ticket import router as ticket_router

app = FastAPI(
    title = "ResolveAI API",
    description = "Backend API for ResolveAI",
    version = "0.1.0"
)

app.include_router(ticket_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to ResolveAI API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }