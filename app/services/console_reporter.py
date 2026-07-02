class ConsoleReporter:
    """
    Prints the market analysis report to the console.
    """

    def print_report(self, result):

        candles = result.candles
        structure = result.structure
        analysis = result.demand_supply

        print("=" * 70)
        print("MARKET RESEARCH LITE")
        print("=" * 70)

        # --------------------------------------------------
        # Data
        # --------------------------------------------------

        print("\nDATA")
        print("-" * 70)
        print(f"Total Candles : {len(candles)}")
        print(f"First Candle  : {candles[0].timestamp}")
        print(f"Last Candle   : {candles[-1].timestamp}")

        # --------------------------------------------------
        # Market Structure
        # --------------------------------------------------

        print("\nMARKET STRUCTURE")
        print("-" * 70)
        print(f"Trend         : {structure.trend}")
        print(f"Swing Highs   : {len(structure.swing_highs)}")
        print(f"Swing Lows    : {len(structure.swing_lows)}")

        if structure.swing_highs:
            print("\nLatest Swing High")
            print(structure.swing_highs[-1])

        if structure.swing_lows:
            print("\nLatest Swing Low")
            print(structure.swing_lows[-1])

        # --------------------------------------------------
        # Demand & Supply
        # --------------------------------------------------

        print("\nDEMAND & SUPPLY")
        print("-" * 70)
        print(f"Demand Zones  : {len(analysis.demand_zones)}")
        print(f"Supply Zones  : {len(analysis.supply_zones)}")

        # --------------------------------------------------
        # Demand Zones
        # --------------------------------------------------

        print("\nLATEST DEMAND ZONES")
        print("-" * 70)

        for zone in analysis.demand_zones[-3:]:

            print(
                f"""
Origin           : {zone.origin.timestamp}
Upper            : {zone.upper_price:.2f}
Lower            : {zone.lower_price:.2f}

Base Candles     : {zone.base.candles}
Impulse Candles  : {zone.impulse.candles}
Impulse Size     : {zone.impulse.size:.2f}

Retests          : {zone.retests}
Broken           : {zone.broken}

Strength         : {zone.strength}
Quality          : {zone.quality}
"""
            )

        # --------------------------------------------------
        # Supply Zones
        # --------------------------------------------------

        print("\nLATEST SUPPLY ZONES")
        print("-" * 70)

        for zone in analysis.supply_zones[-3:]:

            print(
                f"""
Origin           : {zone.origin.timestamp}
Upper            : {zone.upper_price:.2f}
Lower            : {zone.lower_price:.2f}

Base Candles     : {zone.base.candles}
Impulse Candles  : {zone.impulse.candles}
Impulse Size     : {zone.impulse.size:.2f}

Retests          : {zone.retests}
Broken           : {zone.broken}

Strength         : {zone.strength}
Quality          : {zone.quality}
"""
            )

        print()
        print("=" * 70)
        print("PIPELINE EXECUTED SUCCESSFULLY")
        print("=" * 70)