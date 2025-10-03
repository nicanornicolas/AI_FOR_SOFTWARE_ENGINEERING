# coinbot/rules_engine.py
from typing import Dict, Any, List, Callable, Optional
from .config import SUSTAINABILITY_DATA

# --- Rule Function Signature ---
# Each rule function will take API data and return a string, or None if the rule doesn't apply.
Rule = Callable[[Dict[str, Any]], Optional[str]]

# --- Rule 1: Investment Profile (Market Cap) ---
def market_cap_rule(api_data: Dict[str, Any]) -> Optional[str]:
    """Analyzes the coin's market cap to determine its investment profile."""
    market_cap = api_data.get("market_cap", 0)
    if market_cap > 100_000_000_000:  # $100B
        return "A 'blue-chip' crypto, considered a more stable cornerstone of the market."
    elif market_cap > 10_000_000_000:  # $10B
        return "A well-established asset with significant presence, but more room for growth than the top tier."
    else:
        return "A more speculative asset with higher potential volatility and risk."

# --- Rule 2: Profitability Outlook (7-day price trend) ---
def price_trend_rule(api_data: Dict[str, Any]) -> Optional[str]:
    """Analyzes the 7-day price trend for a profitability outlook."""
    price_change = api_data.get("price_change_7d", 0)
    if price_change > 10:
        return f"Very positive short-term trend, showing strong upward momentum ({price_change:.2f}% in 7 days)."
    elif price_change > 2:
        return f"Positive trend, indicating healthy growth ({price_change:.2f}% in 7 days)."
    elif price_change < -10:
        return f"Strongly bearish short-term trend ({price_change:.2f}% in 7 days). High risk."
    elif price_change < -2:
        return f"Cautious outlook, with a downward trend ({price_change:.2f}% in 7 days)."
    else:
        return f"Stable, with minor fluctuations ({price_change:.2f}% in 7 days). A consolidation period."

# --- Rule 3: Sustainability Analysis (Static Data) ---
def sustainability_rule(api_data: Dict[str, Any]) -> Optional[str]:
    """Provides a sustainability analysis based on static data."""
    coin_id = api_data.get("id")
    sustainability_info = SUSTAINABILITY_DATA.get(coin_id, {})
    if sustainability_info:
        energy = sustainability_info['energy_use']
        score = sustainability_info['score']
        return f"Energy use is '{energy}'. With a sustainability score of {score*10:.0f}/10, its environmental impact is a key factor to consider."
    return None

# --- Rule Registry ---
# A list of all the rule functions to be executed.
# This makes it easy to add or remove rules.
RULES: List[Rule] = [
    market_cap_rule,
    price_trend_rule,
    sustainability_rule,
]

# --- Main Advice Generation Function ---
def generate_advice(coin_id: str, api_data: Dict[str, Any]) -> str:
    """
    Generates investment advice by running the API data through a set of rules.

    Args:
        coin_id: The CoinGecko identifier for the cryptocurrency.
        api_data: A dictionary containing the market data from the API.

    Returns:
        A formatted string containing the generated investment advice.
    """
    # Add the coin_id to the api_data so it's accessible to the rules
    api_data["id"] = coin_id
    
    advice_components = []
    for rule in RULES:
        advice = rule(api_data)
        if advice:
            # Get the rule's name and format it for the report
            rule_name = rule.__name__.replace("_rule", "").replace("_", " ").title()
            advice_components.append(f"{rule_name}: {advice}")

    return "\n\n".join(advice_components)