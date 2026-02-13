# Trading Bot – Binance Testnet (CLI)

A Python-based command-line trading bot that places BUY and SELL orders on Binance Testnet.
The bot supports MARKET and LIMIT orders, validates user input, logs API requests and responses, and handles errors gracefully.

The project follows a clean structure with separation between the CLI layer and the Binance API client layer.

---

## Features

* BUY and SELL orders
* MARKET and LIMIT order types
* Command-line interface (CLI)
* Input validation and exception handling
* Structured and reusable codebase
* Logging of API requests, responses, and errors

---

## Setup Steps

### 1. Create Binance Testnet API Keys

* Visit: https://testnet.binance.vision
* Generate an HMAC (system-generated) API key
* Enable Trading permission (or allow selected options)

---

### 2. Set Environment Variables

   Windows: create a .env file and paste your generated api key
   ```
   BINANCE_API_KEY="your_api_key"
   BINANCE_API_SECRET="your_api_secret"
   ```
   Do not commit .env file. 

---

### 3. Install Dependencies
```
pip install -r requirements.txt
```

---

## How to Run 

Run the command in terminal and change symbol, side, type, and quantity.

```
python cli.py --symbol SYMBOL_NAME --side BUY/SELL --type MARKET/LIMIT --quantity 0.01
```
### Place a MARKET Order
Run the command:
``` 
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order
Run the command:
``` 
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

## Expected Output

### For Market Order
```
Order placed successfully
Order ID: 1967904
Status: FILLED
Executed Qty: 0.00100000
Avg Price: N/A
```

### For LIMIT Order:
```
Order placed successfully
Order ID: 1968349
Status: NEW
Executed Qty: 0.00000000
Avg Price: N/A
```
---

## Logging

The application logs locally in trading.log:
* Order request payloads
* Raw Binance API responses
* Validation and API errors

For submission clarity, logs from:
* one successful MARKET order
* one successful LIMIT order
are included in the logs/ directory.

---

## Assumptions

* Binance Spot Testnet is used for order execution
* Trading pair used: BTCUSDT
* Supported order types: MARKET and LIMIT
* No leverage or margin configuration
* CLI-based interaction only

## Note on Binance Futures Testnet

At the time of implementation, Binance Futures Testnet API key generation redirected to Demo Trading UI, and demo futures endpoints returned HTTP 403 for programmatic access.

To ensure a working and verifiable submission, Binance Spot Testnet was used to demonstrate all required functionality (BUY/SELL, MARKET/LIMIT, CLI input, logging, and error handling).

The codebase is structured so Futures endpoints can be integrated with minimal changes once programmatic Futures Testnet access is restored.


```
Project Structure
trading_bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── cli.py
├── logs/
│   ├── market_order.log
│   └── limit_order.log
├── README.md
└── requirements.txt
```

## Summary

This project demonstrates clean Python code, practical API integration, structured logging, and robust error handling using a real-world trading API workflow.