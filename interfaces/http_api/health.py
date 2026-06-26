from fastapi import FastAPI

app = FastAPI()

@app.get("/health", response_model=dict)
def health_check():
    """Health check endpoint to verify the service is up and running."""
    return {"status": "healthy"}