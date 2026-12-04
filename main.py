from fastapi import FastAPI

app = FastAPI(
    title="Products API",
    description="A RESTful API for managing products",
    version="1.0.0",
)

@app.get("/")
def root():
    return {
        "message": "Products API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }
    