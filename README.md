# Binance Futures Testnet Trading Bot

## Features
- Market Order (BUY/SELL)
- Limit Order (BUY/SELL)
- CLI-based input
- Logging system
- Error handling

## Setup
pip install -r requirements.txt

## Run Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000