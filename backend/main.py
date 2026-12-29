from fastapi import FastAPI
from routers import users
app = FastAPI(title="LO Proactive")
app.include_router(users.router)
@app.get("/signup")
@app.get("/")

def get_home():
    return {"message": "LO Proactive is running in the background"}