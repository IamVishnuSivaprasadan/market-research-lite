from app.services.market_data_service import MarketDataService

service = MarketDataService()

candles = service.get_candles(
    symbol="^NSEI",
    interval="5m",
    period="5d",
)

print(candles[0])
print(candles[-1])
print(f"Total Candles: {len(candles)}")