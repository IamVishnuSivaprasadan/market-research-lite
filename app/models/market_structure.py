from dataclasses import dataclass, field
from typing import List

from app.models.candle import Candle


@dataclass(slots=True)
class MarketStructure:

    swing_highs: List[Candle] = field(default_factory=list)
    swing_lows: List[Candle] = field(default_factory=list)

    trend: str = "UNKNOWN"

    higher_highs: List[Candle] = field(default_factory=list)
    higher_lows: List[Candle] = field(default_factory=list)

    lower_highs: List[Candle] = field(default_factory=list)
    lower_lows: List[Candle] = field(default_factory=list)