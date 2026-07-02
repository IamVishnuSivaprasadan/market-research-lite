from dataclasses import dataclass, field
from typing import List

from app.models.zone import Zone


@dataclass(slots=True)
class DemandSupplyAnalysis:

    demand_zones: List[Zone] = field(default_factory=list)

    supply_zones: List[Zone] = field(default_factory=list)