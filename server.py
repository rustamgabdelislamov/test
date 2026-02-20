from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Effective Mobile!"}
# uvicorn server:app --reload --port 8080
