from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

client = Client(
    os.getenv("BINANCE_API_KEY"),
    os.getenv("BINANCE_API_SECRET"),
    testnet=True
)

try:
    account = client.futures_account()

    print("✅ Binance Futures Testnet Connected")
    print("Total Assets Retrieved Successfully")

except Exception as e:
    print("❌ Connection Failed")
    print(e)