from fastapi import FastAPI

app = FastAPI(title="NOMAN DUBBING AI")

@app.get("/")
def home():
    return {"message": "NOMAN DUBBING AI Backend is running"}

@app.get("/health")
def health():
    return {"connected": True}
