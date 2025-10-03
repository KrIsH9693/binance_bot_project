def place_grid_orders(client, symbol, side, total_qty, levels, price_step):
    qty_per_order = total_qty / levels
    price = float(client.futures_mark_price(symbol=symbol)['markPrice'])

    for i in range(levels):
        price_level = round(price + (i * price_step), 2)

        try:
            order = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                timeInForce="GTC",
                quantity=round(qty_per_order, 3),
                price=str(price_level)
            )
            print(f"✅ Grid order {i+1} placed at {price_level}")
        except Exception as e:
            print(f"❌ Error placing grid order {i+1}:", e)
