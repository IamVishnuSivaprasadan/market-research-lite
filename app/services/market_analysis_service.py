from app.analysis.demand_supply import DemandSupplyAnalyzer
from app.analysis.market_structure import MarketStructureAnalyzer
from app.services.market_data_service import MarketDataService

from app.models.market_analysis_result import MarketAnalysisResult

class MarketAnalysisService:
    """
    Executes the complete market analysis pipeline.
    """

    def __init__(self):

        self.market_data_service = MarketDataService()

        self.structure_analyzer = MarketStructureAnalyzer()

        self.demand_supply_analyzer = DemandSupplyAnalyzer()

    def analyze(
        self,
        symbol: str,
        interval: str,
        period: str,
    ):

        candles = self.market_data_service.get_candles(
            symbol=symbol,
            interval=interval,
            period=period,
        )

        structure = self.structure_analyzer.analyze(
            candles
        )

        demand_supply = self.demand_supply_analyzer.analyze(
            candles,
            structure,
        )

        return MarketAnalysisResult(
            candles=candles,
            structure=structure,
            demand_supply=demand_supply,
        )