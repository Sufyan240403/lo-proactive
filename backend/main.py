from fastapi import FastAPI
app = FastAPI(title="LO Proactive")
@app.get("/")

def get_home():
    return {"message": "LO Proactive is running in the background"}