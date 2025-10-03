# CoinBot - A Crypto Advisor Chatbot

CoinBot is a rule-based chatbot that provides cryptocurrency investment advice based on real-time profitability and sustainability metrics. It's designed to be a simple, extensible, and educational tool for those interested in the crypto market.

## Features

- **Real-Time Data:** Pulls live market data from the CoinGecko API.
- **Natural Language Input:** Understands simple user queries like "tell me about bitcoin".
- **Extensible Configuration:** Easily add new cryptocurrencies by editing a JSON file.
- **Ethics Focused:** Includes a clear risk disclaimer with every piece of advice.
- **Robust Logging:** Captures detailed logs for debugging and monitoring.

## Setup

This project uses `uv` for package management.

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd cointrail
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    ```

3.  **Install the required libraries:**
    ```bash
    uv pip install -e .[dev]
    ```

4.  **Download NLTK data:**
    Run the following commands in your terminal once:
    ```bash
    python -m nltk.downloader punkt
    python -m nltk.downloader stopwords
    ```

## Running the Bot

To start the chatbot, run the `main.py` file from the root directory:
```bash
python main.py
```

## Running Tests

To run the test suite, use `uv` to execute `pytest`:
```bash
uv run pytest
```

This will discover and run all the tests in the `tests` directory.

## How It Works

The chatbot follows a simple, four-step process:

1.  **NLP Processing:** It uses `nltk` to extract the cryptocurrency of interest from the user's query.
2.  **API Client:** It fetches the latest market data for the identified coin from the CoinGecko API.
3.  **Rules Engine:** It generates advice based on a set of predefined rules that analyze the coin's market cap, recent performance, and sustainability score.
4.  **User Output:** It presents the advice to the user in a clear and concise format.

## Contributing

Contributions are welcome! If you'd like to add new features, improve the existing code, or fix any bugs, please feel free to open a pull request.