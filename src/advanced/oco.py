 # Simulated OCO: Place one limit order + one stop-limit, cancel the other when one is filled

def place_oco_order(client, symbol, quantity, limit_price, stop_price, stop_limit_price):
    try:
        limit_order = client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=limit_price
        )

        stop_limit_order = client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="STOP_MARKET",
            stopPrice=stop_price,
            quantity=quantity
        )

        print("✅ OCO orders placed (limit + stop-market)")
        return limit_order, stop_limit_order
    except Exception as e:
        print("❌ Error placing OCO:", e)

