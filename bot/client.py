from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

class BinanceSpotTestnetClient:
    def __init__(self, api_key: str, api_secret: str):
        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, **kwargs):
        try:
            return self.client.create_order(**kwargs)
        except (BinanceAPIException, BinanceRequestException) as e:
            raise RuntimeError(f"Binance API error: {e}")
