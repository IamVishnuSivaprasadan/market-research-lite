from dataclasses import dataclass, field
from typing import List

from app.models.candle import Candle


@dataclass(slots=True)
class Base:

    candles: List[Candle] = field(default_factory=list)

    start_index: int = -1

    end_index: int = -1

    high: float = 0.0

    low: float = 0.0

    valid: bool = False

    @property
    def height(self) -> float:
        return self.high - self.low

    @property
    def duration(self) -> int:
        return len(self.candles)