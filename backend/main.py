from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Fast Apply Backend is Running 🚀"}