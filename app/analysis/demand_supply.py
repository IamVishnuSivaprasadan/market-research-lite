from typing import List

from app.analysis.base_analyzer import BaseAnalyzer
from app.analysis.base_detector import BaseDetector
from app.analysis.impulse_analyzer import ImpulseAnalyzer
from app.analysis.metrics_calculator import MetricsCalculator
from app.analysis.zone_scorer import ZoneScorer

from app.models.candle import Candle
from app.models.zone import Zone
from app.models.market_structure import MarketStructure
from app.models.demand_supply_analysis import DemandSupplyAnalysis


class DemandSupplyAnalyzer(BaseAnalyzer):
    """
    Detects and evaluates Demand and Supply zones.
    """

    def __init__(self):

        self.base_detector = BaseDetector()

        self.impulse_analyzer = ImpulseAnalyzer()

        self.metrics_calculator = MetricsCalculator()

        self.zone_scorer = ZoneScorer()

    # =====================================================
    # Public API
    # =====================================================

    def analyze(
        self,
        candles: List[Candle],
        structure: MarketStructure,
    ) -> DemandSupplyAnalysis:

        analysis = DemandSupplyAnalysis()

        analysis.demand_zones = self._find_demand_zones(
            candles,
            structure.swing_lows,
        )

        analysis.supply_zones = self._find_supply_zones(
            candles,
            structure.swing_highs,
        )

        return analysis

    # =====================================================
    # Demand Zones
    # =====================================================

    def _find_demand_zones(
        self,
        candles: List[Candle],
        swing_lows: List[Candle],
    ) -> List[Zone]:

        zones = []

        for swing in swing_lows:

            swing_index = candles.index(swing)

            base = self.base_detector.detect(
                candles,
                swing_index,
            )

            if not base.valid:
                continue

            impulse = self.impulse_analyzer.analyze(
                candles,
                base,
                "DEMAND",
            )

            metrics = self.metrics_calculator.calculate(
                base,
                impulse,
            )

            zone = Zone(
                zone_type="DEMAND",
                upper_price=base.high,
                lower_price=base.low,
                origin=base.candles[-1],
                base=base,
                impulse=impulse,
                metrics=metrics,
            )

            self._count_retests(
                candles,
                zone,
            )

            self._is_broken(
                candles,
                zone,
            )

            zone = self.zone_scorer.score(zone)

            zones.append(zone)

        return zones

    # =====================================================
    # Supply Zones
    # =====================================================

    def _find_supply_zones(
        self,
        candles: List[Candle],
        swing_highs: List[Candle],
    ) -> List[Zone]:

        zones = []

        for swing in swing_highs:

            swing_index = candles.index(swing)

            base = self.base_detector.detect(
                candles,
                swing_index,
            )
            if not base.valid:
                continue
            impulse = self.impulse_analyzer.analyze(
                    candles,
                    base,
                    "SUPPLY",
                )

            metrics = self.metrics_calculator.calculate(
                base,
                impulse,
            )
            
            zone = Zone(
                zone_type="SUPPLY",
                upper_price=base.high,
                lower_price=base.low,
                origin=base.candles[-1],
                base=base,
                impulse=impulse,
                metrics=metrics,
            )

           
            self._count_retests(    
                candles,
                zone,
            )
            self._is_broken(
                candles,
                zone,
            )

            zone = self.zone_scorer.score(zone)

            zones.append(zone)

        return zones

   

    # =====================================================
    # Zone Analysis
    # =====================================================


    def _count_retests(
        self,
        candles: List[Candle],
        zone: Zone,
    ) -> None:
        """
            Counts distinct revisits to the zone.

            A retest is counted only when price:

             Outside
                ↓
            Enters Zone
                ↓
            Leaves Zone

            Remaining inside the zone across multiple candles
            counts as a single retest.
        """

        origin_index = candles.index(zone.origin)

        start = origin_index + zone.impulse.candles

        retests = 0

        inside_zone = False

        for candle in candles[start:]:

            # -----------------------------------------
            # Check whether current candle touches zone
            # -----------------------------------------

            touched = (
                candle.high >= zone.lower_price
                and
                candle.low <= zone.upper_price
                )

            # Price entered the zone
            if touched and not inside_zone:

                retests += 1
                inside_zone = True

            # Price completely left the zone
            elif not touched and inside_zone:

                inside_zone = False

        zone.retests = retests

    def _is_broken(
        self,
        candles: List[Candle],
        zone: Zone,
    ) -> None:
        """
        Determines whether a zone has been invalidated.
        """

        origin_index = candles.index(zone.origin)

        start = (
            origin_index +
            zone.impulse.candles
        )

        if zone.zone_type == "DEMAND":

            for candle in candles[start:]:

                if candle.close < zone.lower_price:

                    zone.broken = True
                    return

        else:

            for candle in candles[start:]:

                if candle.close > zone.upper_price:

                    zone.broken = True
                    return

        zone.broken = False

    