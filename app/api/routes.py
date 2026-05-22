from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.parser import clean_and_export
from app.services.url_service import check_url
from app.services.dns_service import check_dns

router = APIRouter()

class PhishingRequest(BaseModel):
    content: str
  
@router.post("/analyze")  
async def analyze_phishing(request: PhishingRequest):
    
    parse_data = clean_and_export(request.content)
    urls = parse_data.get("urls", [])

    threats=[]
    if urls:
        url_check = await check_url(urls)
        dns_check = await check_dns(urls)
        
        
    if url_check or dns_check:
        threats.extend(list(set(url_check)))
        threats.extend(list(set(dns_check)))
    
    return {
        "veredict": "phishing" if threats else "safe",
        "details": threats
    }