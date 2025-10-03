# coinbot/nlp_processor.py
import nltk
from typing import Optional
from .config import SUPPORTED_COINS

def extract_coin_from_query(user_input: str) -> Optional[str]:
    """
    Uses NLTK to find a supported cryptocurrency in the user's text.

    Args:
        user_input: The raw text input from the user.

    Returns:
        The CoinGecko ID of the coin if found, otherwise None.
    """
    # Tokenize the input and convert to lowercase
    tokens = nltk.word_tokenize(user_input.lower())

    # Check if any token matches a key in our supported coins list
    for token in tokens:
        if token in SUPPORTED_COINS:
            return SUPPORTED_COINS[token]["id"]
            
    return None