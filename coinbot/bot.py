# coinbot/bot.py
import sys
from . import config, nlp_processor, api_client, rules_engine
from .logger import log

def run_bot() -> None:
    """The main function to run the chatbot loop."""
    log.info("CoinBot session started.")
    print(config.BOT_PERSONALITY["welcome"].encode('utf-8').decode(sys.stdout.encoding, 'ignore'))

    while True:
        user_input = input(config.BOT_PERSONALITY["prompt"])
        
        if user_input.lower() in ["quit", "exit"]:
            log.info("User initiated exit.")
            print(config.BOT_PERSONALITY["exit"].encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
            break

        # 1. Process user input with NLP
        coin_id = nlp_processor.extract_coin_from_query(user_input)

        if not coin_id:
            log.warning(f"Could not extract a valid coin from user input: '{user_input}'")
            print(config.BOT_PERSONALITY["error_nlp"].encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
            continue

        # 2. Fetch data from the API
        api_data = api_client.fetch_crypto_data(coin_id)
        
        if not api_data:
            log.error(f"API call failed for coin_id: {coin_id}")
            print(config.BOT_PERSONALITY["error_api"].encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
            continue

        # 3. Generate advice using the rules engine
        advice = rules_engine.generate_advice(coin_id, api_data)
        
        # 4. Format and print the final report
        coin_name = config.SUPPORTED_COINS[coin_id]['name']
        ticker = config.SUPPORTED_COINS[coin_id]['ticker']
        
        print("\n" + "-"*50)
        print(config.BOT_PERSONALITY["report_header"].format(crypto_name=coin_name, ticker=ticker).encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
        print(advice.encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
        print("\n" + config.BOT_PERSONALITY["ethics_alert"].encode('utf-8').decode(sys.stdout.encoding, 'ignore'))
        print("-"*50)