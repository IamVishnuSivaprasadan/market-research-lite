from abc import ABC, abstractmethod
import pandas as pd


class DataSource(ABC):

    @abstractmethod
    def load_data(
        self,
        symbol: str,
        interval: str,
        period: str
    ) -> pd.DataFrame:
        pass