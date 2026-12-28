from fastapi import FastAPI

from app.router import router

app = FastAPI(title="TODO API")
app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to Todo API", "version": "1.0"}
