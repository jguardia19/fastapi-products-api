from fastapi import FastAPI

from app.api.v1.router import api_router

app = FastAPI(
    title="Products API",
    description="A RESTful API for managing products",
    version="1.0.0",
)


app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["System"])
def root():

    return {
        "message": "Products API is running"
    }


@app.get("/health", tags=["System"])
def health():

    return {
        "status": "ok"
    }
    