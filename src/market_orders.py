import os
import sys
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables from ../api.env
load_dotenv(dotenv_path="../api.env")

# Fetch keys from environment
api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_SECRET_KEY")

# Initialize client
client = Client(api_key, api_secret)

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type="MARKET",
            quantity=quantity
        )
        print("✅ Market order placed successfully.")
        print(order)
        return order
    except Exception as e:
        print("❌ Error placing market order:", e)

# CLI usage: python market_orders.py BTCUSDT BUY 0.01
if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python market_orders.py <symbol> <side> <quantity>")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])

    place_market_order(symbol, side, quantity)
