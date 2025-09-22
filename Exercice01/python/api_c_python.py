from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict
import json
import os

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
    character_count: int
    trace: List[TraceItem]

JSON_FILE = "final_responses.json"

@app.post("/stepC")
async def count_chars(data: RequestData):
    try:
        if not data.message:
            raise HTTPException(status_code=400, detail="Message manquant")
        
        char_count = len(data.message)

        updated_trace = data.trace
        updated_trace.append(TraceItem(
            service="service-c",
            language="Python",
            info={"action": "count_chars", "count": str(char_count)},
            timestamp=datetime.now().isoformat()
        ))
        
        response_data = ResponseData(
            message=data.message,
            character_count=char_count,
            trace=updated_trace
        )
        
        if os.path.exists(JSON_FILE):
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = []
        
        existing_data.append(response_data.model_dump())
        
        with open(JSON_FILE, 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        return response_data
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur API C: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9003)