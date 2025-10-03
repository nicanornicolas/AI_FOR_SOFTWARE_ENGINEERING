# tests/test_api_client.py

import pytest
import requests
from coinbot.api_client import fetch_crypto_data

def test_fetch_crypto_data_success(requests_mock):
    """
    Tests the successful fetching of crypto data.
    """
    coin_id = "bitcoin"
    mock_url = f"https://api.coingecko.com/api/v3/coins/{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
    mock_response = {
        "market_data": {
            "current_price": {"usd": 50000},
            "market_cap": {"usd": 1_000_000_000_000},
            "price_change_percentage_7d_in_currency": {"usd": 5.0}
        }
    }
    requests_mock.get(mock_url, json=mock_response)

    expected_data = {
        "price": 50000,
        "market_cap": 1_000_000_000_000,
        "price_change_7d": 5.0
    }
    
    assert fetch_crypto_data(coin_id) == expected_data

def test_fetch_crypto_data_api_error(requests_mock):
    """
    Tests the handling of an API error (e.g., 404 Not Found).
    """
    coin_id = "nonexistentcoin"
    mock_url = f"https://api.coingecko.com/api/v3/coins/{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
    requests_mock.get(mock_url, status_code=404)
    
    assert fetch_crypto_data(coin_id) is None

def test_fetch_crypto_data_request_exception(requests_mock):
    """
    Tests the handling of a network-level request exception.
    """
    coin_id = "bitcoin"
    mock_url = f"https://api.coingecko.com/api/v3/coins/{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
    requests_mock.get(mock_url, exc=requests.exceptions.RequestException("Test Error"))

    assert fetch_crypto_data(coin_id) is None

def test_fetch_crypto_data_missing_data(requests_mock):
    """
    Tests the handling of an API response with missing data fields.
    """
    coin_id = "bitcoin"
    mock_url = f"https://api.coingecko.com/api/v3/coins/{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
    # Simulate a response where 'usd' key is missing from 'current_price'
    mock_response = {
        "market_data": {
            "current_price": {},
            "market_cap": {"usd": 1_000_000_000_000},
            "price_change_percentage_7d_in_currency": {"usd": 5.0}
        }
    }
    requests_mock.get(mock_url, json=mock_response)

    expected_data = {
        "price": 0, # Should default to 0
        "market_cap": 1_000_000_000_000,
        "price_change_7d": 5.0
    }

    assert fetch_crypto_data(coin_id) == expected_data