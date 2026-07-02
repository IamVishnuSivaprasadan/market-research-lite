from dataclasses import dataclass


@dataclass(slots=True)
class MarketMetrics:
    """
    Universal market measurements.

    These metrics are dimensionless (ratios), so they work across
    indices, stocks, forex, crypto, futures, etc.
    """

    base_height: float = 0.0

    average_range: float = 0.0

    compression_ratio: float = 0.0

    impulse_size: float = 0.0

    impulse_ratio: float = 0.0

    efficiency_ratio: float = 0.0