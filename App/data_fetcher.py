import requests
import pandas as pd
import numpy as np

def get_currency(currencies_dict):
    """
    Extracts the code of the first currency from the nested dictionary structure
    returned by REST Countries API (e.g., {"PLN": {"name": "Polish złoty", ...}} -> "PLN").
    """
    if currencies_dict and isinstance(currencies_dict, dict):
        keys = list(currencies_dict.keys())
        if len(keys) > 0:
            return keys[0]
    return None

def fetch_countries_data() -> pd.DataFrame:
    """
    Fetches data for all countries from the official raw GitLab mirror of REST Countries API
    and parses it into a clean, typed Pandas DataFrame.
    """
    url = "https://gitlab.com/restcountries/restcountries/-/raw/master/src/main/resources/countriesV3.1.json"
    
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        raise RuntimeError(f"Failed to fetch data from API {url}: {e}")
        
    countries_list = []
    
    for item in data:
        # Extract name.common
        nazwa = item.get("name", {}).get("common", None)
        
        # Extract capital (safe extraction of first element in a list)
        capitals = item.get("capital", [])
        stolica = capitals[0] if isinstance(capitals, list) and len(capitals) > 0 else None
        
        # Extract region
        region = item.get("region", None)
        
        # Extract subregion
        subregion = item.get("subregion", None)
        
        # Extract population
        populacja = item.get("population", None)
        
        # Extract area
        powierzchnia = item.get("area", None)
        
        # Extract currencies and get the code of the first one
        currencies_dict = item.get("currencies", None)
        waluta = get_currency(currencies_dict)
        
        countries_list.append({
            "nazwa": nazwa,
            "stolica": stolica,
            "region": region,
            "subregion": subregion,
            "populacja": populacja,
            "powierzchnia": powierzchnia,
            "waluta": waluta
        })
        
    df = pd.DataFrame(countries_list)
    
    # Standardize column types
    df["populacja"] = pd.to_numeric(df["populacja"], errors="coerce")
    df["powierzchnia"] = pd.to_numeric(df["powierzchnia"], errors="coerce")
    
    return df
