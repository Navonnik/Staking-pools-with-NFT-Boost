from __future__ import annotations

from typing import Dict, List, Optional

from app.domain.models import StakingPool, StakingPosition


class InMemoryRepository:
    def __init__(self):
        self.pools: Dict[str, StakingPool] = {}
        self.positions: Dict[str, StakingPosition] = {}

    # Pools
    def save_pool(self, pool: StakingPool) -> None:
        self.pools[pool.id] = pool

    def get_pool(self, pool_id: str) -> Optional[StakingPool]:
        return self.pools.get(pool_id)

    def list_pools(self) -> List[StakingPool]:
        return list(self.pools.values())

    # Positions
    def save_position(self, position: StakingPosition) -> None:
        self.positions[position.id] = position

    def get_position(self, position_id: str) -> Optional[StakingPosition]:
        return self.positions.get(position_id)

    def list_positions(self) -> List[StakingPosition]:
        return list(self.positions.values())


