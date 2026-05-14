# Kestra AIOps Platform

AI DevOps Incident Management & Observability Platform using:
- Kestra
- FastAPI
- OpenRouter AI
- Slack Alerts
- Docker Logs Monitoring
- GitHub Actions Integration
- AI Remediation Agents

## Features

- Automated Docker log ingestion
- AI-powered incident analysis
- Severity classification
- Slack alerting
- GitHub Actions incident triggers
- Kestra workflow orchestration
- AI remediation suggestions

---

## Architecture

```text
Docker Logs / GitHub Actions
            |
            v
       Kestra Workflow
            |
            v
     FastAPI AI Analysis
            |
            v
  Slack + Incident Storage
```

## Run Application

### 1. Add OpenRouter API Key and Slack Webhook URL in `.env`

```env
OPENROUTER_API_KEY=your_key
SLACK_WEBHOOK_URL=your_slack_webhook_url
```


### 2. Start Containers

```bash
docker-compose up --build
```

Docker Compose uses the project name `kestra_aiops_platform`, so the API container is created as:

```text
kestra_aiops_platform-api-1
```

## Project Structure

```text
app/
  api/
    routes.py
  services/
    ai_service.py
    docker_logs_service.py
    remediation_service.py
    slack_service.py
  main.py
kestra/
  workflows/
    incident_workflow.yml
.github/
  workflows/
    incident-alert.yml
docker-compose.yml
Dockerfile
requirements.txt
```

## Services

| Service | URL |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger | http://localhost:8000/docs |
| Kestra | http://localhost:8085 |

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/api/v1/analyze-incident` | Analyze incident logs with AI and send Slack alert |
| GET | `/api/v1/docker-logs` | Fetch recent API container logs |
| GET | `/api/v1/error-logs` | Fetch filtered error logs from the API container |
| GET | `/api/v1/test-error` | Raise a test exception to generate error logs |

## Test the API

Analyze a sample incident:

```bash
curl -X POST http://localhost:8000/api/v1/analyze-incident \
  -H "Content-Type: application/json" \
  -d "{\"logs\":\"API gateway returned 502 Bad Gateway\"}"
```

Generate a test error:

```bash
curl http://localhost:8000/api/v1/test-error
```

Fetch filtered error logs:

```bash
curl http://localhost:8000/api/v1/error-logs
```

Fetch recent Docker logs:

```bash
curl http://localhost:8000/api/v1/docker-logs
```

## Kestra Workflow

The workflow is available at:

```text
kestra/workflows/incident_workflow.yml
```

It runs every hour, fetches error logs from:

```text
GET http://host.docker.internal:8000/api/v1/error-logs
```

Then sends those logs to:

```text
POST http://host.docker.internal:8000/api/v1/analyze-incident
```

After starting Kestra, import the workflow manually through the Kestra UI at http://localhost:8085.