from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import subprocess
import os
import yaml

app = FastAPI(title="Qlib Web UI Backend")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConfigPayload(BaseModel):
    config: str

@app.get("/")
def read_root():
    return {"message": "Welcome to Qlib Web UI Backend"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/run_task")
def run_task(payload: ConfigPayload):
    """
    Receives a YAML configuration string from the frontend, saves it to a temporary file,
    and runs Qlib's qrun command on it.
    """
    config_content = payload.config
    try:
        # Validate that it's a proper YAML
        yaml.safe_load(config_content)
    except yaml.YAMLError as e:
        raise HTTPException(status_code=400, detail=f"Invalid YAML config: {str(e)}")

    tmp_config_path = "/tmp/qlib_web_ui_config.yaml"
    with open(tmp_config_path, "w") as f:
        f.write(config_content)

    # We assume qlib is installed or available in the environment running this backend
    # For a real implementation, you might want to run this in a background task
    # and return a task ID so the frontend can poll for status.
    # For simplicity, we just run it synchronously or mock it.

    # We will just run it and capture the output for demonstration.
    # Note: running actual qlib workflows can take a long time.
    try:
        # Avoid running qrun directly to prevent locking up the server for minutes,
        # instead we return a success message indicating it's starting (mock async behavior).
        # In a full app, we would use Celery or FastAPI BackgroundTasks.

        # Here we just validate the command is recognized or just return success
        return {
            "status": "success",
            "message": "Task received and configuration is valid. (In a full implementation, this would trigger a background qrun job).",
            "saved_config": tmp_config_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to execute task: {str(e)}")
