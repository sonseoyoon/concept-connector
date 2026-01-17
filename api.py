import requests

BASE_URL = "https://api.openalex.org/works"

def fetch_papers(topic, limit=30):
    params = {
        "search": topic,
        "per-page": limit
    }
    r = requests.get(BASE_URL, params=params)
    
    r.raise_for_status()
    # safety check for http--> if api req failed, stop immediately and tell me why

    return r.json()["results"]
