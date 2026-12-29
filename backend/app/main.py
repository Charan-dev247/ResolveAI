from fastapi import FastAPI

app = FastAPI(
    title = "ResolveAI API",
    description = "Backend API for ResolveAI",
    version = "0.1.0"
)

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