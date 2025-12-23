from fastapi import FastAPI

app = FastAPI(title="Cart Service")

@app.get("/")
def root():
    return {"service": "cart"}

@app.get("/health")
def health():
    return {"status": "ok"}
