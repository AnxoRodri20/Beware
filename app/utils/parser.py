import re
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def clean_and_export(raw_content: str):
    """
    Toma el texto bruto (puede ser HTML) y extrae:
    1. Texto limpio de etiquetas.
    2. Lista de URLs únicas.
    3. Dominios de esas URLs para análisis posterior.
    """
    # cleans the raw content by removing HTML tags and extra whitespace
    soup = BeautifulSoup(raw_content, 'html.parser')
    
    for script_or_style in soup(["script", "style"]):
        script_or_style.decompose()
    
    clean_text = soup.get_text(separator=' ', strip=True)
    clean_text = " ".join(clean_text.split())
    
    # extract URLs
    url_pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+[/\w\.-]*'
    found_urls = re.findall(url_pattern, raw_content)
    
    unique_urls = list(dict.fromkeys(found_urls))
    
    # extract domains
    domains = []
    
    for url in unique_urls:
        try:
            domain = urlparse(url).netloc
            if domain:
                domains.append(domain)
        except Exception as e:
            continue
    return {
        "clean_text": clean_text,
        "urls": unique_urls,
        "domains": list(set(domains))
    }