import pandas as pd

from app.indicators.base_indicator import BaseIndicator


class EMAIndicator(BaseIndicator):

    def __init__(self, period: int = 20):
        self.period = period

    def calculate(self, df: pd.DataFrame) -> pd.DataFrame:

        if "Close" not in df.columns:
            raise ValueError("Close column not found.")

        ema_column = f"EMA_{self.period}"

        df[ema_column] = (
            df["Close"]
            .ewm(span=self.period, adjust=False)
            .mean()
        )

        return df