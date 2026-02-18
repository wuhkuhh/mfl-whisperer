import os
from dotenv import load_dotenv
from mfl.client import mfl_get

def main():
    load_dotenv()
    league_id = os.getenv("MFL_LEAGUE_ID")
    api_key = os.getenv("MFL_API_KEY")
    
    if not league_id:
        raise SystemExit("Missing MFL_LEAGUE_ID in .env")
        
    # Basic test call. We'll start with league info.
    params = {
        "TYPE": "league",
        "L": league_id,
        "JSON": "1",
    }
    
    # If you have an API key, include it (some endpoints require it)
    if api_key:
        params["APIKEY"] = api_key
        
    data = mfl_get(params)
    print(data[:1000])  # print just the first chunk so it doesn't spam
    
if __name__ == "__main__":
    main()    