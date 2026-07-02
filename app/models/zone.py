from dataclasses import dataclass, field
from typing import Optional

from app.models.base import Base
from app.models.candle import Candle
from app.models.impulse import Impulse
from app.models.market_metrics import MarketMetrics


@dataclass(slots=True)
class Zone:
    """
    Represents a Demand or Supply zone.

    A Zone is built from:
        Base
            ↓
        Impulse
            ↓
        Metrics
            ↓
        Score
    """

    # -------------------------------------------------
    # Identity
    # -------------------------------------------------

    zone_type: str

    # -------------------------------------------------
    # Price Boundaries
    # -------------------------------------------------

    upper_price: float

    lower_price: float

    # -------------------------------------------------
    # Origin
    # -------------------------------------------------

    origin: Candle

    # -------------------------------------------------
    # Components
    # -------------------------------------------------

    base: Optional[Base] = None

    impulse: Optional[Impulse] = None

    metrics: Optional[MarketMetrics] = None

    # -------------------------------------------------
    # State
    # -------------------------------------------------

    retests: int = 0

    broken: bool = False

    # -------------------------------------------------
    # Final Evaluation
    # -------------------------------------------------

    strength: float = 0.0

    quality: str = "D"

    # -------------------------------------------------
    # Convenience Properties
    # -------------------------------------------------

    @property
    def height(self) -> float:
        return self.upper_price - self.lower_price

    @property
    def is_fresh(self) -> bool:
        return self.retests == 0

    @property
    def is_valid(self) -> bool:
        return not self.broken