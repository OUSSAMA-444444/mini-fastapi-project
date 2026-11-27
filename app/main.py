from fastapi import FastAPI
from app.api.routes import  router 

app = FastAPI(
    title="Mini AI Assistant",
    description="A project to practice FastAPI",
    version="1.0.0"
)


app.include_router(router)

@app.get("/")
def home():
    return {"message": "Welcome to Mini AI Assist"}



@app.get('/health') 
def  health_check() :  
    return  {"status": "healthy",
        "service": "AI Assistant",
        "version": "1.0.0"}