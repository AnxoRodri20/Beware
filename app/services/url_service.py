import httpx
import os
from dotenv import load_dotenv


load_dotenv()
API_KEY_GOOGLE_SAFE_BROWSING = os.getenv("API_KEY_GOOGLE_SAFE_BROWSING")
GOOGLE_SAFE_BROWSING_URL = "https://safebrowsing.googleapis.com/v4/threatMatches:find"

async def check_url(url_list: list):
    
    if not API_KEY_GOOGLE_SAFE_BROWSING:
        return {"error": "API key for Google Safe Browsing is not set."}
    
    if not url_list:
        return []
    
    params ={
        "key": API_KEY_GOOGLE_SAFE_BROWSING,
    }
    
    payload = {
        "client": {
            "clientId": "Beware",
            "clientVersion": "1.0.0"
        },
        "threatInfo": {
            "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE"],
            "platformTypes": ["ANY_PLATFORM"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [{"url": u} for u in url_list]
        }
    }

    headers = {
        "Content-Type": "application/json"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(GOOGLE_SAFE_BROWSING_URL,headers=headers, params=params, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                threats = data.get("matches", [])
                toret = []
                for threat in threats:
                    toret.append({
                        "url": threat['threat']['url'],
                        "type": threat['threatType']
                    })
                return toret
            else:
                return {"error": f"Google Safe Browsing API error: {response.status_code}"}
       
        except Exception as e:
            return {"error": f"An unexpected error occurred: {str(e)}"}