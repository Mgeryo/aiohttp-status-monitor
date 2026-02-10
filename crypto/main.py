"""
Crypto Price Tracker
---------------------------
Асинхронный скрипт для одновременного получения курса Биткоина (BTC)
с трех популярных бирж: Binance, CoinGecko, Coinbase.

Использует:
- aiohttp для асинхронных запросов
- asyncio.gather для параллельного выполнения
"""

import asyncio
from aiohttp import ClientSession

BINANCE_URL = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
COINBASE_URL = "https://api.coinbase.com/v2/prices/BTC-USD/spot"

async def fetch_json(url: str, session: ClientSession):
    try:
        async with session.get(url, timeout=5, ssl=False) as response:
            return await response.json()
    except Exception:
        return 'Error'
    
async def main():
    async with ClientSession() as session:
        task1 = asyncio.create_task(fetch_json(BINANCE_URL, session))
        task2 = asyncio.create_task(fetch_json(COINGECKO_URL, session))
        task3 = asyncio.create_task(fetch_json(COINBASE_URL, session))

        print("Запрашиваю курсы с 3 бирж... ⏳")

        results = await asyncio.gather(task1, task2, task3)

        binance, coingecko, coinbase = results

        # Binance
        if binance != "Error" and 'price' in binance:
            price = float(binance['price'])
            print(f"🔶 Binance: {price:.2f}")
        else:
            print("🔶 Binance: Error")    

        # CoinGecko    
        if coingecko != "Error" and 'bitcoin' in coingecko:
            price = float(coingecko['bitcoin']['usd'])
            print(f"🦎 Coingecko: {price:.2f}")
        else:    
            print("🦎 Coingecko: Error")   

        # Coinbase           
        if coinbase != "Error" and 'data' in coinbase:
            price = float(coinbase['data']['amount'])
            print(f"🔵 Coinbase: {price:.2f}")
        else:
            print("🔵 Coinbase: Error")      

if __name__ == "__main__":
    asyncio.run(main())