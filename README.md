# Binance Futures Testnet Trading Bot

## Overview

A Python-based trading bot for Binance Futures Testnet (USDT-M) that supports placing MARKET and LIMIT orders through a command-line interface (CLI).

## Features

- Place MARKET orders
- Place LIMIT orders
- Support for BUY and SELL orders
- Command-line interface using argparse
- Input validation
- Structured project architecture
- Logging of API requests and responses
- Exception handling for API and runtime errors

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── README.md
├── requirements.txt
└── .env
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv trading_bot_venv
```

### 2. Activate Virtual Environment

Windows:

```bash
trading_bot_venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

## Logging

All API requests, responses, and errors are stored in:

```text
logs/trading.log
```

## Error Handling

The application handles:

- Invalid order side
- Invalid order type
- Invalid quantity values
- Missing LIMIT order price
- Binance API exceptions
- Unexpected runtime errors

## Assumptions

- Binance Futures Testnet account is active
- Valid API credentials are provided
- Sufficient testnet balance is available