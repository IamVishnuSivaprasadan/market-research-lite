from abc import ABC, abstractmethod
import pandas as pd


class BaseIndicator(ABC):

    @abstractmethod
    def calculate(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate the indicator and return the updated DataFrame."""
        pass