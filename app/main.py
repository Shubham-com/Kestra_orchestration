from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Kestra AIOps Platform")

app.include_router(router)

@app.get("/")
async def root():
    return {"status": "running"}
