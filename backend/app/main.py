from fastapi import FastAPI
from app.api.routes.tasks import router as tasks_router


app = FastAPI(title="WebPilot AI")
app.include_router(tasks_router, prefix="/api/v1/tasks", tags=["Tasks"])
@app.get("/")
def home():
    return {"message": "WebPilotAI backend is running"}

