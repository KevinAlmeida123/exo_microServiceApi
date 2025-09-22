# client/client.py
import requests
import json
from datetime import datetime

def main():
    FASTAPI_URL = "http://localhost:8000/process"
    
    message = "Hello Word from Client!"
    

    payload = {
        "message": message,
        "trace": []
    }
    
    print(f"Envoi du message: {message}")
    
    try:
        response = requests.post(FASTAPI_URL, json=payload)
        response.raise_for_status()

        result = response.json()
        print("\nRéponse finale:")
        print(f"Message: {result['message']}")
        print(f"Nombre de traces: {len(result['trace'])}")
        
        print("\nDétail des traces:")
        for trace in result['trace']:
            print(f"- {trace['service']} ({trace['language']}): {trace['info']}")
            
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la communication: {e}")

if __name__ == "__main__":
    main()