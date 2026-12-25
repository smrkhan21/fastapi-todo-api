from fastapi import FastAPI

app = FastAPI(title="TODO API")


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "Welcome to Todo API", "version": "1.0"}