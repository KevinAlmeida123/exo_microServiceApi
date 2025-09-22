from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict
import httpx

app = FastAPI()

class TraceItem(BaseModel):
    service: str
    language: str
    info: Dict[str, str]
    timestamp: str

class RequestData(BaseModel):
    message: str
    trace: List[TraceItem] = []

class ResponseData(BaseModel):
    message: str
    trace: List[TraceItem]

API_C_URL = "http://localhost:9003/stepC"

@app.post("/stepB")
async def reverse_message(data: RequestData):
    reversed_message = data.message[::-1]

    updated_trace = data.trace
    updated_trace.append(TraceItem(
        service="service-b",
        language="Python",
        info={"action": "reverse"},
        timestamp=datetime.now().isoformat()
    ))
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            API_C_URL,
            json={
                "message": reversed_message,
                "trace": [item.dict() for item in updated_trace]
            }
        )
        
        return response.json()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9002)