from typing import List

from app.analysis.base_analyzer import BaseAnalyzer
from app.models.candle import Candle
from app.models.market_structure import MarketStructure


class MarketStructureAnalyzer(BaseAnalyzer):
    """
    Detects market structure using configurable swing detection.

    A swing high is the highest high inside a configurable window.

    A swing low is the lowest low inside a configurable window.
    """

    def __init__(
        self,
        swing_window: int = 5,
        min_candle_distance: int = 5,
    ):
        self.swing_window = swing_window
        self.min_candle_distance = min_candle_distance

    def analyze(
        self,
        candles: List[Candle],
    ) -> MarketStructure:

        if len(candles) < (self.swing_window * 2 + 1):
            raise ValueError("Not enough candles to analyze market structure.")

        structure = MarketStructure()

        structure.swing_highs = self._find_swing_highs(candles)
        structure.swing_lows = self._find_swing_lows(candles)

        structure.trend = self._determine_trend(structure)

        return structure

    # --------------------------------------------------------
    # Swing Highs
    # --------------------------------------------------------

    def _find_swing_highs(
        self,
        candles: List[Candle],
    ) -> List[Candle]:

        swing_highs = []

        last_index = -99999

        for i in range(
            self.swing_window,
            len(candles) - self.swing_window,
        ):

            current = candles[i]

            left = candles[
                i - self.swing_window:i
            ]

            right = candles[
                i + 1:i + self.swing_window + 1
            ]

            highest = max(
                candle.high
                for candle in left + right
            )

            if current.high > highest:

                if (
                    i - last_index
                    >= self.min_candle_distance
                ):
                    swing_highs.append(current)
                    last_index = i

        return swing_highs

    # --------------------------------------------------------
    # Swing Lows
    # --------------------------------------------------------

    def _find_swing_lows(
        self,
        candles: List[Candle],
    ) -> List[Candle]:

        swing_lows = []

        last_index = -99999

        for i in range(
            self.swing_window,
            len(candles) - self.swing_window,
        ):

            current = candles[i]

            left = candles[
                i - self.swing_window:i
            ]

            right = candles[
                i + 1:i + self.swing_window + 1
            ]

            lowest = min(
                candle.low
                for candle in left + right
            )

            if current.low < lowest:

                if (
                    i - last_index
                    >= self.min_candle_distance
                ):
                    swing_lows.append(current)
                    last_index = i

        return swing_lows

    # --------------------------------------------------------
    # Trend
    # --------------------------------------------------------

    def _determine_trend(
        self,
        structure: MarketStructure,
    ) -> str:

        if (
            len(structure.swing_highs) < 2
            or len(structure.swing_lows) < 2
        ):
            return "UNKNOWN"

        last_high = structure.swing_highs[-1]
        prev_high = structure.swing_highs[-2]

        last_low = structure.swing_lows[-1]
        prev_low = structure.swing_lows[-2]

        higher_high = last_high.high > prev_high.high
        higher_low = last_low.low > prev_low.low

        lower_high = last_high.high < prev_high.high
        lower_low = last_low.low < prev_low.low

        if higher_high and higher_low:
            return "UPTREND"

        if lower_high and lower_low:
            return "DOWNTREND"

        return "SIDEWAYS"