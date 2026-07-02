from app.models.base import Base
from app.models.market_metrics import MarketMetrics
from app.models.impulse import Impulse


class MetricsCalculator:
    """
    Calculates universal market metrics.

    All metrics are normalized so they work across
    indices, forex, stocks, crypto, commodities, etc.
    """

    def calculate(
        self,
        base: Base,
        impulse: Impulse,
    ) -> MarketMetrics:

        metrics = MarketMetrics()

        metrics.base_height = self._base_height(base)

        metrics.average_range = self._average_range(base)

        metrics.compression_ratio = self._compression_ratio(
            metrics.base_height,
            metrics.average_range,
        )

        metrics.impulse_size = impulse.size

        metrics.impulse_ratio = self._impulse_ratio(
            impulse.size,
            metrics.base_height,
        )

        metrics.efficiency_ratio = self._efficiency_ratio(
            impulse.candles,
            base.duration,
        )

        return metrics

    # -------------------------------------------------

    def _base_height(
        self,
        base: Base,
    ) -> float:

        return base.high - base.low

    # -------------------------------------------------

    def _average_range(
        self,
        base: Base,
    ) -> float:

        if not base.candles:
            return 0

        total = sum(
            candle.high - candle.low
            for candle in base.candles
        )

        return total / len(base.candles)

    # -------------------------------------------------

    def _compression_ratio(
        self,
        base_height: float,
        average_range: float,
    ) -> float:

        if average_range == 0:
            return 0

        return base_height / average_range

    # -------------------------------------------------

    def _impulse_ratio(
        self,
        impulse_size: float,
        base_height: float,
    ) -> float:

        if base_height == 0:
            return 0.0

        return impulse_size / base_height

    # -------------------------------------------------

    def _efficiency_ratio(
        self,
        impulse_candles: int,
        base_candles: int,
    ) -> float:

        if base_candles == 0:
            return 0.0

        return impulse_candles / base_candles