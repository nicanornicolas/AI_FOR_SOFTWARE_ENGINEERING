# tests/test_nlp_processor.py

import pytest
from coinbot.nlp_processor import extract_coin_from_query

# Use pytest.mark.parametrize to run the same test with different inputs
@pytest.mark.parametrize("query, expected_id", [
    ("tell me about bitcoin", "bitcoin"),
    ("what do you think of ETH?", "ethereum"),
    ("how is ada doing", "cardano"),
    ("give me info on Doge", "dogecoin"),
    ("just the ticker btc", "bitcoin"),
    ("what is xrp?", None), # Test for an unsupported coin
    ("what is happening in the market?", None), # Test for no coin mention
])
def test_extract_coin_from_query(query, expected_id):
    """
    Tests the NLP function with various user inputs.
    """
    assert extract_coin_from_query(query) == expected_id