from fastapi import FastAPI
from api.database import SessionLocal
from api.models import AppModel

from rq import Queue
import redis

from worker.tasks import deploy_app

app = FastAPI()

# Redis connection
redis_conn = redis.Redis(host="localhost", port=6379)

# Queue
q = Queue("deployments", connection=redis_conn)

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/apps")
def create_app(name: str, repo_url: str):
    db = SessionLocal()

    app_model = AppModel(
        name=name,
        repo_url=repo_url
    )

    db.add(app_model)
    db.commit()

    return {"status": "created"}

@app.post("/deploy")
def deploy(repo_url: str, app_name: str):

    q.enqueue(
        deploy_app,
        repo_url,
        app_name
    )

    return {
        "status": "queued",
        "app_name": app_name
    }
