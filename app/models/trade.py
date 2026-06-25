from dataclasses import dataclass


@dataclass(slots=True)
class Trade:
    symbol: str
    direction: str
    entry: float
    stop_loss: float
    target: float
    risk_reward: float