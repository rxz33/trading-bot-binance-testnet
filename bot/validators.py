def validate_order_inputs(order_type, quantity, price=None):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders")

    if order_type not in {"MARKET", "LIMIT"}:
        raise ValueError("Invalid order type")
