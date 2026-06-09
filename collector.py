import time
import os
import requests
from dotenv import load_dotenv
from db import get_connection, insert_tick

load_dotenv()

COINS = os.environ.get("COINS", "bitcoin,ethereum,solana")
POLL_INTERVAL = int(os.environ.get("POLL_INTERVAL", "60"))

def fetch_prices(coins):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coins,
        "vs_currencies": "usd",
        "include_market_cap": "true",
        "include_24hr_vol": "true",
        "include_24hr_change": "true"
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def main():
    print("Starting collector...")
    conn = get_connection()

    while True:
        try:
            data = fetch_prices(COINS)
            for coin_id, values in data.items():
                insert_tick(
                    conn=conn,
                    symbol=coin_id,
                    price=values.get("usd"),
                    market_cap=values.get("usd_market_cap"),
                    volume_24h=values.get("usd_24h_vol"),
                    price_change_24h=values.get("usd_24h_change"),
                    source="coingecko"
                )
                print(f"{coin_id}: ${values.get('usd')}")
        except Exception as e:
            print(f"Error: {e}")

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
