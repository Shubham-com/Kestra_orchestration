from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_service import analyze_logs
from app.services.slack_service import send_slack_alert
from app.services.remediation_service import remediate
from app.services.docker_logs_service import get_docker_logs
from app.services.docker_logs_service import get_error_logs

router = APIRouter(prefix="/api/v1")

class IncidentRequest(BaseModel):
    logs: str

@router.post("/analyze-incident")
async def analyze(payload: IncidentRequest):

    result = analyze_logs(payload.logs)

    send_slack_alert(result)

    remediation = remediate(payload.logs)

    return {
        "analysis": result,
        "remediation": remediation
    }
    
@router.get("/docker-logs")
async def docker_logs():

    logs = get_docker_logs()

    return {
        "logs": logs
    }
    
@router.get("/test-error")
async def test_error():

    raise Exception("Redis connection refused")

@router.get("/error-logs")
async def error_logs():

    logs = get_error_logs()

    return logs
