from abc import ABC, abstractmethod
from typing import List

from app.models.candle import Candle


class BaseAnalyzer(ABC):

    @abstractmethod
    def analyze(self, candles: List[Candle]):
        """
        Analyze market data.
        """
        pass