from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from detector import detect_sqli, detect_xss, detect_traversal
from parser import parse_line
from reporter import save_to_csv 
import csv
import os

app = FastAPI()

# Allow CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#1. API Class : The Contract
class LogRequest(BaseModel):
    log_line:str


#2. The Endpoint : The Logic
@app.post("/analyze")

def analyze_log(request:LogRequest):
    log_dict=parse_line(request.log_line)

    if not log_dict:
        return {"status":"INVALID LOG"}

    threats=[]
    if detect_sqli(log_dict):
        threats.append("SQLI")
    if detect_xss(log_dict):
        threats.append("XSS")
    if detect_traversal(log_dict):
        threats.append("TRAVERSAL")
    if threats:
        save_to_csv(log_dict,threats)
    return{
        "ip":log_dict.get("ip"),
        "status": "danger" if threats else "safe",
        "threats":threats
    }

@app.get("/api/stats")
def get_stats():
    alerts_count = 0
    if os.path.exists('alerts.csv'):
        with open('alerts.csv', 'r') as f:
            alerts_count = sum(1 for line in f) - 1 # Exclude header
    
    blocked_count = 0
    if os.path.exists('blocked_ips.txt'):
        with open('blocked_ips.txt', 'r') as f:
            blocked_count = sum(1 for line in f)
            
    return {
        "total_alerts": max(0, alerts_count),
        "total_blocked": blocked_count,
        "status": "active"
    }

@app.get("/api/alerts")
def get_alerts():
    alerts = []
    if os.path.exists('alerts.csv'):
        with open('alerts.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                alerts.append(row)
    return alerts[-10:] # Return last 10 alerts

@app.get("/api/blocked")
def get_blocked_ips():
    blocked = []
    if os.path.exists('blocked_ips.txt'):
        with open('blocked_ips.txt', 'r') as f:
            blocked = f.read().splitlines()
    return blocked

@app.get("/")
def home():
    return FileResponse('static/index.html')

# Mount static files (create the folder first)
if not os.path.exists('static'):
    os.makedirs('static')

app.mount("/static", StaticFiles(directory="static"), name="static")


