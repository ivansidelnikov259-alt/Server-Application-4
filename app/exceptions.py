from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Union

# Custom exception classes
class CustomExceptionA(Exception):
    def __init__(self, message: str = "Custom Exception A occurred"):
        self.message = message
        super().__init__(self.message)

class CustomExceptionB(Exception):
    def __init__(self, message: str = "Custom Exception B occurred"):
        self.message = message
        super().__init__(self.message)

# Error response model
class ErrorResponse(BaseModel):
    status_code: int
    error_type: str
    message: str
    detail: Union[str, dict, None] = None

# Custom exception handlers
def register_exception_handlers(app):
    
    @app.exception_handler(CustomExceptionA)
    async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
        return JSONResponse(
            status_code=400,
            content=ErrorResponse(
                status_code=400,
                error_type="CustomExceptionA",
                message=exc.message,
                detail="Bad request due to custom condition"
            ).model_dump()
        )
    
    @app.exception_handler(CustomExceptionB)
    async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
        return JSONResponse(
            status_code=404,
            content=ErrorResponse(
                status_code=404,
                error_type="CustomExceptionB",
                message=exc.message,
                detail="Resource not found"
            ).model_dump()
        )
    
    @app.exception_handler(ValueError)
    async def value_error_handler(request: Request, exc: ValueError):
        return JSONResponse(
            status_code=422,
            content=ErrorResponse(
                status_code=422,
                error_type="ValidationError",
                message="Invalid value provided",
                detail=str(exc)
            ).model_dump()
        )