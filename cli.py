import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceSpotTestnetClient
from bot.orders import create_order
from bot.logging_config import setup_logger

def main():
    load_dotenv()  

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("API credentials not found. Set BINANCE_API_KEY and BINANCE_API_SECRET.")
        return

    logger = setup_logger("trading_bot", "logs/trading.log")

    client = BinanceSpotTestnetClient(api_key, api_secret)

    try:
        response = create_order(
            client=client,
            logger=logger,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        print("Order placed successfully")

        if isinstance(response, dict) and response:
            print(f"Order ID: {response.get('orderId', 'Not available yet')}")
            print(f"Status: {response.get('status', 'Not available yet')}")
            print(f"Executed Qty: {response.get('executedQty', 'Not available yet')}")
            print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        else:
            print("Order accepted by Binance.")
            print("Execution details not immediately available (Futures Testnet behavior).")

    except Exception as e:
        logger.error(str(e))
        print(f"Failed to place order: {e}")

if __name__ == "__main__":
    main()
