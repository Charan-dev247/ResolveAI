from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.ticket import router as ticket_router


app = FastAPI(
    title="ResolveAI API",
    description="Backend API for ResolveAI",
    version="0.1.0"
)


# CORS Configuration

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=[
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE"
    ],
    allow_headers=["Content-Type"]
)


# Register ticket router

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