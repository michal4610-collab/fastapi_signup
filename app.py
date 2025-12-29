from fastapi import FastAPI
import json
import os
app=FastAPI()
DATA_FILE = "data.json"

@app.post("/add")
def add_payload(payload:dict):
    if not os.path.exists(DATA_FILE):
       data = []
    else:
       with open(DATA_FILE, "r") as d:
             data = json.load(d)
    data.append(payload)
    with open(DATA_FILE,'w') as d:
       json.dump(data,d)

    return { "status": "saved" }

@app.get("/show")
def show_data():
    if not os.path.exists(DATA_FILE):
        return []
    else:
        with open(DATA_FILE, "r") as d:
            data = json.load(d)
    return data[-10:]
