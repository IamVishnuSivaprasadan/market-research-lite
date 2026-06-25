# app/data/yfinance_loader.py

from __future__ import annotations

import pandas as pd
import yfinance as yf

from app.data.datasource import DataSource


class YahooFinanceLoader(DataSource):
    """
    Yahoo Finance implementation of the DataSource interface.

    Responsibilities
    ----------------
    - Validate user input
    - Download OHLCV data
    - Clean the DataFrame
    - Standardize column names
    - Return a consistent DataFrame
    """

    VALID_INTERVALS = {
        "1m",
        "2m",
        "5m",
        "15m",
        "30m",
        "60m",
        "90m",
        "1h",
        "1d",
        "5d",
        "1wk",
        "1mo",
        "3mo",
    }

    VALID_PERIODS = {
        "1d",
        "5d",
        "1mo",
        "3mo",
        "6mo",
        "1y",
        "2y",
        "5y",
        "10y",
        "ytd",
        "max",
    }

    REQUIRED_COLUMNS = {
        "Datetime",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume",
    }

    def validate_inputs(
        self,
        symbol: str,
        interval: str,
        period: str,
    ) -> None:
        """Validate user inputs."""

        if not symbol or not symbol.strip():
            raise ValueError("Symbol cannot be empty.")

        if interval not in self.VALID_INTERVALS:
            raise ValueError(
                f"Invalid interval '{interval}'. "
                f"Supported: {sorted(self.VALID_INTERVALS)}"
            )

        if period not in self.VALID_PERIODS:
            raise ValueError(
                f"Invalid period '{period}'. "
                f"Supported: {sorted(self.VALID_PERIODS)}"
            )

    def load_data(
        self,
        symbol: str,
        interval: str = "5m",
        period: str = "5d",
    ) -> pd.DataFrame:
        """
        Download and return cleaned OHLCV data.
        """

        self.validate_inputs(symbol, interval, period)

        df = yf.download(
            tickers=symbol,
            interval=interval,
            period=period,
            auto_adjust=True,
            progress=False,
        )

        if df.empty:
            raise ValueError(f"No data found for '{symbol}'.")

        df = self.clean_dataframe(df)
        df = self.standardize_columns(df)

        self._validate_dataframe(df)

        return df

    def clean_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean raw Yahoo Finance data.
        """

        df = df.copy()

        # Flatten MultiIndex columns if present
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Reset index so Datetime becomes a column
        df.reset_index(inplace=True)

        # Remove duplicate rows
        df.drop_duplicates(inplace=True)

        # Remove rows containing missing values
        df.dropna(inplace=True)

        # Sort by datetime
        if "Datetime" in df.columns:
            df.sort_values("Datetime", inplace=True)

        elif "Date" in df.columns:
            df.sort_values("Date", inplace=True)

        df.reset_index(drop=True, inplace=True)

        return df

    def standardize_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize DataFrame columns across all data sources.
        """

        df = df.copy()

        # Rename Date -> Datetime
        if "Date" in df.columns:
            df.rename(columns={"Date": "Datetime"}, inplace=True)

        # Drop Adjusted Close if it exists
        if "Adj Close" in df.columns:
            df.drop(columns=["Adj Close"], inplace=True)

        required_columns = [
            "Datetime",
            "Open",
            "High",
            "Low",
            "Close",
            "Volume",
        ]

        missing = [col for col in required_columns if col not in df.columns]

        if missing:
            raise ValueError(f"Missing columns: {missing}")

        return df[required_columns]

    def _validate_dataframe(self, df: pd.DataFrame) -> None:
        """
        Validate the cleaned DataFrame.
        """

        if df.empty:
            raise ValueError("The DataFrame is empty.")

        missing = self.REQUIRED_COLUMNS - set(df.columns)

        if missing:
            raise ValueError(
                f"Missing required columns: {sorted(missing)}"
            )

        if df["Datetime"].duplicated().any():
            raise ValueError("Duplicate timestamps detected.")