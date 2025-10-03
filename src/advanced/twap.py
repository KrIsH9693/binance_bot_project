import time

def place_twap_order(client, symbol, side, quantity, intervals, parts):
    part_qty = quantity / parts

    for i in range(parts):
        try:
            order = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=round(part_qty, 6)
            )
            print(f"✅ Part {i+1}/{parts} order placed.")
            time.sleep(intervals)
        except Exception as e:
            print(f"❌ Error in TWAP part {i+1}: {e}")

