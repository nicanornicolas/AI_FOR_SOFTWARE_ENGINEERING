# tests/test_rules_engine.py

import pytest
from coinbot.rules_engine import (
    market_cap_rule,
    price_trend_rule,
    sustainability_rule,
    generate_advice,
)

# --- Test Individual Rules ---

@pytest.mark.parametrize("market_cap, expected_substring", [
    (200_000_000_000, "'blue-chip' crypto"),
    (50_000_000_000, "well-established asset"),
    (5_000_000_000, "more speculative asset"),
])
def test_market_cap_rule(market_cap, expected_substring):
    """Tests the market_cap_rule with different market caps."""
    api_data = {"market_cap": market_cap}
    advice = market_cap_rule(api_data)
    assert expected_substring in advice

@pytest.mark.parametrize("price_change, expected_substring", [
    (15.5, "Very positive short-term trend"),
    (5.0, "Positive trend"),
    (-15.5, "Strongly bearish short-term trend"),
    (-5.0, "Cautious outlook"),
    (0.5, "Stable, with minor fluctuations"),
])
def test_price_trend_rule(price_change, expected_substring):
    """Tests the price_trend_rule with different price changes."""
    api_data = {"price_change_7d": price_change}
    advice = price_trend_rule(api_data)
    assert expected_substring in advice

@pytest.mark.parametrize("coin_id, expected_substring", [
    ("bitcoin", "sustainability score of 3/10"),
    ("ethereum", "sustainability score of 8/10"),
    ("cardano", "sustainability score of 9/10"),
    ("dogecoin", "sustainability score of 2/10"),
])
def test_sustainability_rule(coin_id, expected_substring):
    """Tests the sustainability_rule with different coins."""
    api_data = {"id": coin_id}
    advice = sustainability_rule(api_data)
    assert expected_substring in advice

# --- Test the Main generate_advice Function ---

def test_generate_advice_integration():
    """
    Tests the main generate_advice function to ensure it correctly
    assembles advice from all the individual rules.
    """
    coin_id = "bitcoin"
    mock_api_data = {
        "market_cap": 200_000_000_000,
        "price_change_7d": 15.5,
    }
    
    advice = generate_advice(coin_id, mock_api_data)
    
    # Check that the output contains advice from all three rules
    assert "Market Cap: A 'blue-chip' crypto" in advice
    assert "Price Trend: Very positive short-term trend" in advice
    assert "Sustainability: Energy use is 'High'" in advice
    assert isinstance(advice, str)