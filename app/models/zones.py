from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Zone:
    zone_type: str          # Demand or Supply
    upper_price: float
    lower_price: float
    created_at: datetime
    strength: float = 0.0
    retests: int = 0
    is_valid: bool = True