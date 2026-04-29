from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from app.routers import products, users
from app.exceptions import register_exception_handlers, CustomExceptionA, CustomExceptionB, ErrorResponse
from app.database import engine, Base
from pydantic import ValidationError

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Project", description="Control Work #4")

# Register custom exception handlers
register_exception_handlers(app)

# Include routers
app.include_router(products.router)
app.include_router(users.router)

# Pydantic validation error handler
@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content=ErrorResponse(
            status_code=422,
            error_type="PydanticValidationError",
            message="Validation error",
            detail=exc.errors()
        ).model_dump()
    )

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Project"}

@app.get("/health")
def health_check():
    return {"status": "ok"}