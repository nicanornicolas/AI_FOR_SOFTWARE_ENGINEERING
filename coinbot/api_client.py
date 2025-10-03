# coinbot/api_client.py
import requests
from typing import Dict, Any, Optional
from .config import API_BASE_URL
from .logger import log

def fetch_crypto_data(coin_id: str) -> Optional[Dict[str, Any]]:
    """
    Fetches real-time data for a given coin_id from the CoinGecko API.

    Args:
        coin_id: The CoinGecko identifier for the cryptocurrency (e.g., "bitcoin").

    Returns:
        A dictionary containing market data, or None if an error occurs.
    """
    try:
        # Construct the full API URL
        url = f"{API_BASE_URL}{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
        
        data = response.json()
        
        # Extract the specific data we need
        market_data = {
            "price": data["market_data"]["current_price"].get("usd", 0),
            "market_cap": data["market_data"]["market_cap"].get("usd", 0),
            "price_change_7d": data["market_data"].get("price_change_percentage_7d_in_currency", {}).get("usd", 0)
        }
        return market_data

    except requests.exceptions.RequestException as e:
        log.error(f"API Error fetching data for {coin_id}: {e}")
        return None