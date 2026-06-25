from typing import List

import pandas as pd

from app.data.yfinance_loader import YahooFinanceLoader
from app.models.candle import Candle


class MarketDataService:
    """
    Service responsible for retrieving market data and converting it
    into domain objects.
    """

    def __init__(self):
        self.loader = YahooFinanceLoader()

    def get_candles(
        self,
        symbol: str,
        interval: str = "5m",
        period: str = "5d",
    ) -> List[Candle]:

        df = self.loader.load_data(
            symbol=symbol,
            interval=interval,
            period=period,
        )

        return self._dataframe_to_candles(df)

    def _dataframe_to_candles(
        self,
        df: pd.DataFrame,
    ) -> List[Candle]:

        candles = []

        for _, row in df.iterrows():

            candles.append(
                Candle(
                    timestamp=row["Datetime"],
                    open=float(row["Open"]),
                    high=float(row["High"]),
                    low=float(row["Low"]),
                    close=float(row["Close"]),
                    volume=float(row["Volume"]),
                )
            )

        return candles