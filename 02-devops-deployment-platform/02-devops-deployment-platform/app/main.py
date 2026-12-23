import time
from fastapi import FastAPI,Request
from prometheus_client import Counter,Histogram,generate_latest,CONTENT_TYPE_LATEST
from starlette.responses import Response
app=FastAPI(title="DevOps Demo API",version="1.0.0")
REQUESTS=Counter("http_requests_total","Nombre de requêtes HTTP",["method","path","status"])
LATENCY=Histogram("http_request_duration_seconds","Durée des requêtes",["path"])
@app.middleware("http")
async def collect_metrics(request:Request,call_next):
 start=time.perf_counter(); response=await call_next(request); duration=time.perf_counter()-start
 REQUESTS.labels(request.method,request.url.path,str(response.status_code)).inc(); LATENCY.labels(request.url.path).observe(duration)
 return response
@app.get("/")
def home(): return {"service":"devops-demo","message":"Service opérationnel"}
@app.get("/health")
def health(): return {"status":"healthy"}
@app.get("/metrics")
def metrics(): return Response(generate_latest(),media_type=CONTENT_TYPE_LATEST)
