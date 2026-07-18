from fastapi import FastAPI

app = FastAPI(
    title="Vikram AI",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "app": "Vikram AI",
        "status": "running",
        "version": "0.1.0"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
