from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict


@dataclass
class StakingPool:
    id: str
    name: str
    base_apr: float  # e.g., 0.12 for 12%
    min_lock_days: int
    early_exit_penalty: float  # fraction of unclaimed rewards to be penalized, e.g., 0.5
    rarity_multipliers: Dict[str, float]


@dataclass
class StakingPosition:
    id: str
    pool_id: str
    owner: str
    amount: float
    nft_rarity: str
    start_time: datetime
    last_claim_time: datetime
    is_closed: bool = False
    claimed_rewards: float = 0.0
    closed_time: datetime | None = None


