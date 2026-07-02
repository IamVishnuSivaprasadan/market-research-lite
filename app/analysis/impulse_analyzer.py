from app.models.base import Base
from app.models.candle import Candle
from app.models.impulse import Impulse


class ImpulseAnalyzer:
    """
    Measures the initial price expansion away from a detected base.

    Universal implementation:
    - Uses price expansion instead of candle colour.
    - Stops when momentum is lost.
    - Never produces a negative impulse.
    """

    def __init__(
        self,
        max_impulse_candles: int = 20,
        allowed_failures: int = 2,
    ):
        self.max_impulse_candles = max_impulse_candles
        self.allowed_failures = allowed_failures

    def analyze(
        self,
        candles: list[Candle],
        base: Base,
        direction: str,
    ) -> Impulse:

        impulse = Impulse()

        if not base.valid:
            return impulse

        start = base.end_index + 1

        if start >= len(candles):
            return impulse

        impulse.valid = True

        # =====================================================
        # DEMAND
        # =====================================================

        if direction == "DEMAND":

            highest = base.high
            failures = 0

            for candle in candles[start:start + self.max_impulse_candles]:

                impulse.candles += 1

                # New expansion
                if candle.high > highest:

                    highest = candle.high
                    failures = 0

                else:

                    failures += 1

                # Momentum lost
                if failures >= self.allowed_failures:
                    break

            impulse.highest_price = highest
            impulse.lowest_price = base.low

            impulse.size = max(
                0.0,
                highest - base.low,
            )

        # =====================================================
        # SUPPLY
        # =====================================================

        else:

            lowest = base.low
            failures = 0

            for candle in candles[start:start + self.max_impulse_candles]:

                impulse.candles += 1

                # New expansion
                if candle.low < lowest:

                    lowest = candle.low
                    failures = 0

                else:

                    failures += 1

                if failures >= self.allowed_failures:
                    break

            impulse.highest_price = base.high
            impulse.lowest_price = lowest

            impulse.size = max(
                0.0,
                base.high - lowest,
            )

        return impulse