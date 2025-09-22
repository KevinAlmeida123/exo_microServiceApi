# server_fastapi.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
from typing import List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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

API_A_URL = "http://localhost:9001/stepA"

@app.post("/process", response_model=ResponseData)
async def process_message(data: RequestData):
    try:
        logger.info(f"Serveur FastAPI: Réception message: '{data.message}'")
        logger.info(f"Trace initiale: {len(data.trace)} éléments")
        
        initial_trace = data.trace if data.trace else []
        
        logger.info("Serveur FastAPI: Appel à l'API A...")
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                API_A_URL,
                json={
                    "message": data.message,
                    "trace": [item.dict() for item in initial_trace]  
                },
                timeout=30.0
            )
            
            if response.status_code != 200:
                error_msg = f"Erreur API A: {response.status_code} - {response.text}"
                logger.error(error_msg)
                raise HTTPException(status_code=500, detail=error_msg)
            
            logger.info("Serveur FastAPI: Réponse reçue de l'API A")
            return response.json()
            
    except httpx.RequestError as e:
        error_msg = f"Erreur communication API A: {str(e)}"
        logger.error(error_msg)
        raise HTTPException(status_code=500, detail=error_msg)
    except Exception as e:
        error_msg = f"Erreur interne: {str(e)}"
        logger.error(error_msg)
        raise HTTPException(status_code=500, detail=error_msg)

@app.get("/")
async def root():
    return {
        "message": "Serveur FastAPI démarré", 
        "status": "OK",
        "port": 8000,
        "target_api": "API A (port 9001)"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Main Server - FastAPI",
        "port": 8000
    }

if __name__ == "__main__":
    import uvicorn
    logger.info(" Serveur FastAPI démarré sur le port 8000")
    logger.info(" Point d'entrée: http://localhost:8000/process")
    logger.info(" Appelle l'API A: http://localhost:9001/stepA")
    uvicorn.run(app, host="0.0.0.0", port=8000)