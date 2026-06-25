from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Signal:
    strategy: str
    direction: str
    confidence: float
    timestamp: datetime
    reason: str