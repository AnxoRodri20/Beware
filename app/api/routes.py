from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.parser import clean_and_export
from app.services.url_service import check_url
from app.services.dns_service import check_dns
from app.services.nlp_service import nlp_analysis

router = APIRouter()

class PhishingRequest(BaseModel):
    content: str
  
@router.post("/analyze")  
async def analyze_phishing(request: PhishingRequest):
    # 1. Parse content (Extract URLs and clean text)
    parse_data = clean_and_export(request.content)
    urls = parse_data.get("urls", [])
    clean_text = parse_data.get("clean_text", "")

    threats = []
    
    # Default structure: Assuming the input is clean
    toret = {
        "veredict": "safe",
        "details": {
            "risk_level": "low",
            "score": 0.0,
            "tactics": [],
            "short_reason": "No threats detected in links or malicious patterns found in the text."
        }
    }
    
    # 2. LAYER 1: Technical Analysis (URLs and DNS)
    if urls:
        url_check = await check_url(urls)
        dns_check = await check_dns(urls)
        
        if url_check or dns_check:
            threats.extend(list(set(url_check)))
            threats.extend(list(set(dns_check)))
            
            # If URLs are blacklisted, trigger the alert immediately
            toret = {
                "veredict": "phishing",
                "details": {
                    "risk_level": "high",
                    "score": 1.0,  # Total technical block
                    "tactics": ["Malicious link detected", "Suspicious domain"],
                    "short_reason": f"Dangerous links found in blacklists or DNS reputation checks failed: {', '.join(threats)}"
                }
            }
            return toret  # Stop execution early, threat found

    # 3. LAYER 2: AI Analysis (If links were safe OR there were no links at all)
    if clean_text:
        nlp_check = await nlp_analysis(clean_text)
        
        # Ensure Gemini API did not return an internal error
        if "error" not in nlp_check:
            # Extract keys exactly as they come from your Gemini prompt
            is_phishing = nlp_check.get("is_phishing", False)
            
            toret = {
                "veredict": "phishing" if is_phishing else "safe",
                "details": {
                    "risk_level": nlp_check.get("risk_level", "low"),
                    "score": nlp_check.get("score", 0.0),
                    "tactics": nlp_check.get("tactics", []),
                    "short_reason": nlp_check.get("short_reason", "Text analyzed successfully.")
                }
            }
            
    # 4. Return the unified JSON object back to your frontend javascript
    return toret