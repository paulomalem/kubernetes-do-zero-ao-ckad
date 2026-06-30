import os
import time
from fastapi import FastAPI, Response

app = FastAPI(title="CKAD Demo API")

# Marca o instante em que o processo iniciou (usado pelo startupProbe)
_START_TIME = time.time()
STARTUP_DELAY = int(os.getenv("STARTUP_DELAY", "15"))  # segundos de "inicialização lenta"
############################################################################################
@app.get("/health")
def health():
    return {"status": "ok"}
############################################################################################
@app.get("/health/startup")
def startup_probe(response: Response):

    elapsed = time.time() - _START_TIME
    if elapsed < STARTUP_DELAY:
        response.status_code = 503
        return {
            "status": "initializing",
            "elapsed_seconds": round(elapsed, 1),
            "ready_in_seconds": round(STARTUP_DELAY - elapsed, 1),
        }
    return {"status": "started", "elapsed_seconds": round(elapsed, 1)}
############################################################################################
@app.get("/health/ready")
def readiness_probe():
    return {"status": "ready"}
############################################################################################
@app.get("/health/live")
def liveness_probe():
    return {"status": "alive"}
############################################################################################
@app.get("/info")
def info():
    return {
        "STARTUP_DELAY": os.getenv("STARTUP_DELAY", "nao-definido"),
        "POD_NAME": os.getenv("POD_NAME", "nao-definido"),
        "POD_NAMESPACE": os.getenv("POD_NAMESPACE", "nao-definido"),
    }
############################################################################################
@app.get("/secret-info")
def secret_info():
    raw = os.getenv("SECRET_MESSAGE", "")
    if len(raw) > 5:
        masked = raw[:3] + "*" * (len(raw) - 5) + raw[-2:]
    elif raw:
        masked = "***"
    else:
        masked = "(nao-definido)"

    return {
        "SECRET_MESSAGE": masked
    }
