from dataclasses import dataclass


@dataclass(slots=True)
class Impulse:

    size: float = 0.0

    candles: int = 0

    highest_price: float = 0.0

    lowest_price: float = 0.0

    valid: bool = False