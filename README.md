Crypto Price Monitors (BTC & SOL)

This repository contains two simple, lightweight Python scripts designed to track the real-time prices of Bitcoin (BTC) and Solana (SOL) in Brazilian Reais (BRL) and send instant desktop notifications whenever a price change is detected.

What They Do

Real-Time Tracking: The scripts continuously monitor the market prices by fetching data from free public APIs every 30 seconds.
Smart Alerts:  They compare the latest fetched price with the previous one. A notification is triggered only if the price actually changes, avoiding spam.
Desktop Notifications: Uses native system pop-ups to show the current coin value right on your screen, so you don't need to keep a browser tab open.

How They Work

1. Bitcoin_monitor.py: Fetches the current purchase price of Bitcoin using the AwesomeAPI.
2. Solana_monitor.py: Tracks the Solana price using the CoinGecko API.

Both scripts run in a continuous loop directly inside your terminal and interact with your operating system's notification system.

Requirements

If you want to run the source code directly, you will need Python installed along with the following libraries:

bash
pip install requests plyer
