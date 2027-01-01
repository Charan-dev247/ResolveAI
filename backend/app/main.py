
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.api.ticket import router as ticket_router
from app.db.database import get_db

from app.services.ticket_service import (
    TicketNotFoundError,
    InvalidAssignmentError,
)


app = FastAPI(
    title="ResolveAI API",
    description="Backend API for ResolveAI",
    version="0.1.0",
)


# CORS Configuration

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=[
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE",
    ],
    allow_headers=["Content-Type"],
)


# Register ticket router

app.include_router(ticket_router)


# Root endpoint

@app.get("/")
def root():
    return {
        "message": "Welcome to ResolveAI API"
    }


# Application health check

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Database health check

@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1")).scalar_one()

        return {"status": "ok"}

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )


# Global exception handlers

@app.exception_handler(TicketNotFoundError)
async def ticket_not_found_handler(
    request: Request,
    exc: TicketNotFoundError,
):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


@app.exception_handler(InvalidAssignmentError)
async def invalid_assignment_handler(
    request: Request,
    exc: InvalidAssignmentError,
):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )
