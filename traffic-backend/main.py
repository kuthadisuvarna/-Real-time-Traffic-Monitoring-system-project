# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from pymongo import MongoClient

app = FastAPI(title="Cloud Traffic Monitoring Backend")

# Database setup
MONGO_URI = "mongodb+srv://<username>:<password>@cluster0.mongodb.net/trafficDB?retryWrites=true&w=majority"
client = MongoClient(MONGO_URI)
db = client.trafficDB
traffic_collection = db.traffic_data

# Pydantic model
class TrafficData(BaseModel):
    vehicle_count: int
    vehicle_types: dict = {}  # {"car":5,"bus":2}
    location: str
    timestamp: str = None

# Add traffic data
@app.post("/add_traffic")
def add_traffic(data: TrafficData):
    if not data.timestamp:
        data.timestamp = datetime.utcnow().isoformat()
    traffic_collection.insert_one(data.dict())
    return {"message": "Traffic data added successfully."}

# Get latest traffic data
@app.get("/latest_traffic/{location}")
def latest_traffic(location: str):
    record = traffic_collection.find_one({"location": location}, sort=[("_id", -1)])
    if not record:
        return {"message": "No data found"}
    record["_id"] = str(record["_id"])
    return record
