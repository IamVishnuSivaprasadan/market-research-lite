from app.services.console_reporter import ConsoleReporter
from app.services.market_analysis_service import MarketAnalysisService


def main():

    service = MarketAnalysisService()

    result = service.analyze(
        symbol="^NSEI",
        interval="15m",
        period="1mo",
    )

    ConsoleReporter().print_report(result)


if __name__ == "__main__":
    main()