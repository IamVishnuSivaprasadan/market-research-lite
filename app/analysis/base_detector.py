from typing import List

from app.models.base import Base
from app.models.candle import Candle


class BaseDetector:
    """
    Detects consolidation bases preceding swing highs/lows.

    The detector is completely market agnostic.

    It relies on relative candle body size and candle range
    rather than absolute price values.
    """

    def __init__(
        self,
        body_threshold: float = 0.50,
        range_threshold: float = 0.70,
        lookback: int = 20,
        min_base_candles: int = 2,
        max_base_candles: int = 6,
    ):

        self.body_threshold = body_threshold
        self.range_threshold = range_threshold

        self.lookback = lookback

        self.min_base_candles = min_base_candles
        self.max_base_candles = max_base_candles

    # ==================================================
    # Public API
    # ==================================================

    def detect(
        self,
        candles: List[Candle],
        swing_index: int,
    ) -> Base:
        """
        Detect the consolidation base immediately before
        a swing.
        """

        base = Base()

        if swing_index <= 0:
            return base

        base_indexes = []

        current = swing_index - 1

        while current >= 0:

            if len(base_indexes) >= self.max_base_candles:
                break

            if self._is_base_candle(
                candles,
                current,
            ):
                base_indexes.append(current)
                current -= 1
            else:
                break

        base_indexes.reverse()

        if len(base_indexes) < self.min_base_candles:
            return base

        base.start_index = base_indexes[0]
        base.end_index = base_indexes[-1]

        base.candles = [
            candles[i]
            for i in base_indexes
        ]

        base.high = max(
            candle.high
            for candle in base.candles
        )

        base.low = min(
            candle.low
            for candle in base.candles
        )
        base.valid = True

        return base

    # ==================================================
    # Helpers
    # ==================================================

    def _is_base_candle(
        self,
        candles: List[Candle],
        index: int,
    ) -> bool:

        average_body = self._average_body_size(
            candles,
            index,
        )

        average_range = self._average_range(
            candles,
            index,
        )

        if average_body == 0 or average_range == 0:
            return False

        candle = candles[index]

        body = self._body_size(candle)

        candle_range = self._range(candle)

        return (
            body <= average_body * self.body_threshold
            and
            candle_range <= average_range * self.range_threshold
        )

    # --------------------------------------------------

    def _average_body_size(
        self,
        candles: List[Candle],
        end_index: int,
    ) -> float:

        start = max(
            0,
            end_index - self.lookback,
        )

        bodies = [
            self._body_size(candle)
            for candle in candles[start:end_index]
        ]

        if not bodies:
            return 0.0

        return sum(bodies) / len(bodies)

    # --------------------------------------------------

    def _average_range(
        self,
        candles: List[Candle],
        end_index: int,
    ) -> float:

        start = max(
            0,
            end_index - self.lookback,
        )

        ranges = [
            self._range(candle)
            for candle in candles[start:end_index]
        ]

        if not ranges:
            return 0.0

        return sum(ranges) / len(ranges)

    # --------------------------------------------------

    @staticmethod
    def _body_size(
        candle: Candle,
    ) -> float:

        return abs(
            candle.close -
            candle.open
        )

    # --------------------------------------------------

    @staticmethod
    def _range(
        candle: Candle,
    ) -> float:

        return (
            candle.high -
            candle.low
        )