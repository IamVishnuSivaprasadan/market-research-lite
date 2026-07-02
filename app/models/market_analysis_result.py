from dataclasses import dataclass
from typing import List

from app.models.candle import Candle
from app.models.market_structure import MarketStructure
from app.models.demand_supply_analysis import DemandSupplyAnalysis


@dataclass(slots=True)
class MarketAnalysisResult:
    """
    Complete result of a market analysis.
    """

    candles: List[Candle]

    structure: MarketStructure

    demand_supply: DemandSupplyAnalysis