pip install -r requirements.txt

Run MARKET Order syntax:
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Run LIMIT order syntax:
python -m bot.cli --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 30000

Before running the bot, replace the placeholder API credentials in client.py with your Binance Futures Testnet API credentials.