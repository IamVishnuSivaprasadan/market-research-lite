# Market Research Lite Architecture

## Overview

Market Research Lite is a modular Python application that analyzes market data
using a layered architecture.

The project is organized into independent components so that each layer has a
single responsibility.

Console Application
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

## Project Structure

app/

analysis/
Business logic and market analysis algorithms.

data/
Market data providers.

models/
Domain models used throughout the application.

services/
Application orchestration and reporting.

main.py
Application entry point.