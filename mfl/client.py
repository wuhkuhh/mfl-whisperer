import os
import requests

BASE_URL = "https://api.myfantasyleague.com/2025/export"

def mfl_get(params: dict) -> str:
    """
    Simple helper to call MFL export API.
    Returns response text (often XML).
    """
    r = requests.get(BASE_URL, params=params, timeout=30)
    r.raise_for_status()
    return r.text
    
def get_league(params: dict) -> str:
    return mfl_get(params)