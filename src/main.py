from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def read_health():
    return {"status": "Healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("SERVICE_PORT", "8000"))