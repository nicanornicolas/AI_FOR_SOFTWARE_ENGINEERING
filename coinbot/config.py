# coinbot/config.py

import json
from pathlib import Path
from .logger import log

# --- Path Configuration ---
# Use pathlib for robust path handling
_config_path = Path(__file__).parent / "coins.json"

# --- Function to Load Coin Data ---
def _load_coin_data():
    """Loads coin data from the JSON configuration file."""
    try:
        with open(_config_path, "r") as f:
            data = json.load(f)
            # Basic validation to ensure keys exist
            if "supported_coins" not in data or "sustainability_data" not in data:
                log.error("'supported_coins' or 'sustainability_data' not found in coins.json.")
                return {}, {}
            return data["supported_coins"], data["sustainability_data"]
    except FileNotFoundError:
        log.error(f"Configuration file not found at: {_config_path}")
        return {}, {}
    except json.JSONDecodeError:
        log.error(f"Error decoding JSON from: {_config_path}")
        return {}, {}

# --- API Configuration ---
API_BASE_URL = "https://api.coingecko.com/api/v3/coins/"

# --- Bot Personality Configuration ---
BOT_PERSONALITY = {
    "welcome": "👋 Hello! I'm CoinBot. Ask me about a cryptocurrency (e.g., 'What's the outlook for Bitcoin?').",
    "prompt": "\nYour question > ",
    "exit": "Happy to help! Remember to invest wisely. Goodbye for now! 🚀",
    "error_nlp": "🤔 Sorry, I didn't catch which cryptocurrency you're asking about. Please mention a specific coin name or ticker.",
    "error_api": "😥 Oh no! I'm having trouble fetching the latest data. Please try again in a moment.",
    "report_header": "💡 Here is my analysis for {crypto_name} ({ticker}):",
    "ethics_alert": "❗️ Important: This is not financial advice. The crypto market is highly volatile. Always do your own research (DYOR)! 🌱"
}

# --- Load Coin Data ---
# Load the data once when the module is imported
SUPPORTED_COINS, SUSTAINABILITY_DATA = _load_coin_data()

# Log a summary of the loaded data
log.info(f"Loaded {len(SUPPORTED_COINS)} supported coin entries.")
log.info(f"Loaded sustainability data for {len(SUSTAINABILITY_DATA)} coins.")