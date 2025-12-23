from fastapi import FastAPI

app = FastAPI(title="Payment Service")

@app.get("/")
def root():
    return {"service": "payment"}

@app.get("/health")
def health():
    return {"status": "ok"}
