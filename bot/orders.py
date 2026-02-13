from bot.validators import validate_order_inputs

def create_order(client, logger, symbol, side, order_type, quantity, price=None):
    validate_order_inputs(order_type, quantity, price)

    order_payload = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        order_payload["price"] = price
        order_payload["timeInForce"] = "GTC"

    logger.info(f"Placing order: {order_payload}")

    response = client.place_order(**order_payload)

    logger.info("Order response received")
    logger.info(repr(response))

    return response
