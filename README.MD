# Market Research Lite

A modular Python application for market structure analysis and demand/supply zone detection using historical market data.

This project demonstrates clean software architecture, object-oriented design, and modular analysis pipelines while serving as the foundation for future quantitative research tools.

---

## Features

- Download historical market data using Yahoo Finance
- Convert raw data into domain models
- Detect market structure
- Identify swing highs and swing lows
- Detect demand and supply zones
- Analyze impulse strength
- Calculate market metrics
- Score detected zones
- Generate a structured console report

---

## Project Structure

```
market_research_lite/

app/
│
├── analysis/
│   ├── base_analyzer.py
│   ├── base_detector.py
│   ├── demand_supply.py
│   ├── impulse_analyzer.py
│   ├── market_structure.py
│   ├── metrics_calculator.py
│   └── zone_scorer.py
│
├── data/
│   ├── datasource.py
│   └── yfinance_loader.py
│
├── models/
│
├── services/
│   ├── console_reporter.py
│   ├── market_analysis_service.py
│   └── market_data_service.py
│
└── main.py

docs/
LICENSE
README.md
requirements.txt
```

---

## Architecture

```
main.py
    │
    ▼
ConsoleReporter
    │
    ▼
MarketAnalysisService
    │
    ▼
MarketDataService
    │
    ▼
Analysis Layer
    │
    ├── MarketStructureAnalyzer
    ├── DemandSupplyAnalyzer
    ├── BaseDetector
    ├── ImpulseAnalyzer
    ├── MetricsCalculator
    └── ZoneScorer
    │
    ▼
Domain Models
```

---

## Analysis Pipeline

```
Market Data
      │
      ▼
Candle Models
      │
      ▼
Market Structure
      │
      ▼
Swing Detection
      │
      ▼
Demand & Supply Detection
      │
      ▼
Impulse Analysis
      │
      ▼
Metrics Calculation
      │
      ▼
Zone Scoring
      │
      ▼
Console Report
```

---

## Technologies

- Python 3
- Pandas
- yfinance
- Object-Oriented Programming
- Dataclasses
- Type Hints

---

## Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/market-research-lite.git

cd market-research-lite
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it.

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application.

```bash
python -m app.main
```

---

## Example Output

```
======================================================================
MARKET RESEARCH LITE
======================================================================

DATA
----------------------------------------------------------------------
Total Candles : 526

MARKET STRUCTURE
----------------------------------------------------------------------
Trend : UPTREND

DEMAND & SUPPLY
----------------------------------------------------------------------
Demand Zones : 0
Supply Zones : 3

PIPELINE EXECUTED SUCCESSFULLY
======================================================================
```

---

## Future Improvements

- FastAPI REST API
- React Dashboard
- Interactive Charts
- PostgreSQL Integration
- Backtesting Engine
- Multiple Data Sources
- Strategy Evaluation
- Research Dashboard

---

## Learning Objectives

This project was built to strengthen practical skills in:

- Python
- Software Architecture
- Object-Oriented Programming
- Layered Application Design
- Domain Modeling
- Market Data Analysis

---

## License

This project is licensed under the MIT License.

---

## Author

**Vishnu Sivaprasadan**

Software Engineer | Python Developer | Market Research & Trading Systems