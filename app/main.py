from fastapi import FastAPI
from app.metrics import get_system_metrics
from app.alerts import check_alerts

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Monitoring System Running"}

@app.get("/metrics")
def metrics():
    data = get_system_metrics()
    alerts = check_alerts(data)

    return {
        "metrics": data,
        "alerts": alerts
    }