from app.models.zone import Zone


class ZoneScorer:
    """
    Universal Zone Scoring Engine

    Maximum Score = 100
    """

    def score(
        self,
        zone: Zone,
    ) -> Zone:

        score = 0.0

        score += self._compression_score(zone)   # 20
        score += self._impulse_score(zone)       # 30
        score += self._efficiency_score(zone)    # 20
        score += self._freshness_score(zone)     # 15
        score += self._validity_score(zone)      # 15

        zone.strength = round(min(score, 100), 2)
        zone.quality = self._assign_grade(zone.strength)

        return zone

    # ==================================================
    # Compression (20)
    # ==================================================

    def _compression_score(
        self,
        zone: Zone,
    ) -> float:

        ratio = zone.metrics.compression_ratio

        if ratio <= 0.30:
            return 20

        if ratio <= 0.50:
            return 18

        if ratio <= 0.75:
            return 15

        if ratio <= 1.00:
            return 10

        return 5

    # ==================================================
    # Impulse (30)
    # ==================================================

    def _impulse_score(
        self,
        zone: Zone,
    ) -> float:

        ratio = zone.metrics.impulse_ratio

        if ratio >= 4:
            return 30

        if ratio >= 3:
            return 25

        if ratio >= 2:
            return 20

        if ratio >= 1.5:
            return 15

        if ratio >= 1:
            return 10

        return 0

    # ==================================================
    # Efficiency (20)
    # ==================================================

    def _efficiency_score(
        self,
        zone: Zone,
    ) -> float:

        ratio = zone.metrics.efficiency_ratio

        if ratio >= 3:
            return 20

        if ratio >= 2:
            return 16

        if ratio >= 1:
            return 12

        if ratio >= 0.5:
            return 8

        return 4

    # ==================================================
    # Freshness (15)
    # ==================================================

    def _freshness_score(
        self,
        zone: Zone,
    ) -> float:

        if zone.retests == 0:
            return 15

        if zone.retests == 1:
            return 12

        if zone.retests == 2:
            return 10

        if zone.retests == 3:
            return 8

        if zone.retests <= 5:
            return 5

        return 2

    # ==================================================
    # Validity (15)
    # ==================================================

    def _validity_score(
        self,
        zone: Zone,
    ) -> float:

        return 15 if not zone.broken else 5

    # ==================================================
    # Final Grade
    # ==================================================

    def _assign_grade(
        self,
        score: float,
    ) -> str:

        if score >= 85:
            return "A"

        if score >= 70:
            return "B"

        if score >= 55:
            return "C"

        return "D"