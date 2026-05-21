# Binance Trading Bot

## Features
- Supports MARKET orders
- Supports LIMIT orders
- CLI interface using Click
- Logging enabled
- Uses Binance Futures Demo API
- Environment variables using .env

## Setup

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
.\venv\Scripts\Activate
```

Install:

```bash
pip install -r requirements.txt
```

Run MARKET:

```bash
python main.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001
```

Run LIMIT:

```bash
python main.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 90000
```

## Folder Structure

bot/
logs/
main.py
.env
README.md
