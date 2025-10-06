from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List

from dateutil.relativedelta import relativedelta

from app.domain.models import StakingPool, StakingPosition
from app.repositories.memory import InMemoryRepository
from app.utils.ids import generate_id


SECONDS_IN_DAY = 86400


class StakingService:
    def __init__(self, repo: InMemoryRepository | None = None):
        self.repo = repo or InMemoryRepository()

    # Pools
    def create_pool(
        self,
        name: str,
        base_apr: float,
        min_lock_days: int,
        early_exit_penalty: float,
        rarity_multipliers: Dict[str, float],
    ) -> StakingPool:
        pool = StakingPool(
            id=generate_id("pool"),
            name=name,
            base_apr=base_apr,
            min_lock_days=min_lock_days,
            early_exit_penalty=early_exit_penalty,
            rarity_multipliers=rarity_multipliers,
        )
        self.repo.save_pool(pool)
        return pool

    def list_pools(self) -> List[StakingPool]:
        return self.repo.list_pools()

    # Positions
    def stake(
        self,
        pool_id: str,
        owner: str,
        amount: float,
        nft_rarity: str,
    ) -> StakingPosition:
        pool = self.repo.get_pool(pool_id)
        if not pool:
            raise ValueError("Pool not found")
        if nft_rarity not in pool.rarity_multipliers:
            raise ValueError("Unsupported NFT rarity")
        if amount <= 0:
            raise ValueError("Amount must be positive")

        now = datetime.now(timezone.utc)
        position = StakingPosition(
            id=generate_id("pos"),
            pool_id=pool_id,
            owner=owner,
            amount=amount,
            nft_rarity=nft_rarity,
            start_time=now,
            last_claim_time=now,
        )
        self.repo.save_position(position)
        return position

    def _calc_effective_apr(self, pool: StakingPool, rarity: str) -> float:
        return pool.base_apr * pool.rarity_multipliers[rarity]

    def _elapsed_days(self, start: datetime, end: datetime) -> float:
        seconds = (end - start).total_seconds()
        return max(0.0, seconds / SECONDS_IN_DAY)

    def _pending_rewards(self, position: StakingPosition, now: datetime) -> float:
        pool = self.repo.get_pool(position.pool_id)
        apr_eff = self._calc_effective_apr(pool, position.nft_rarity)
        days = self._elapsed_days(position.last_claim_time, now)
        return position.amount * apr_eff * (days / 365.0)

    def preview_rewards(self, position_id: str) -> Dict[str, float]:
        position = self.repo.get_position(position_id)
        if not position:
            raise ValueError("Position not found")
        now = datetime.now(timezone.utc)
        pool = self.repo.get_pool(position.pool_id)
        pending = self._pending_rewards(position, now)
        elapsed_total_days = self._elapsed_days(position.start_time, now)
        early = elapsed_total_days < pool.min_lock_days
        penalty_fraction = pool.early_exit_penalty if early else 0.0
        preview_after_penalty = pending * (1 - penalty_fraction)
        return {
            "pending_rewards": round(pending, 8),
            "early_exit": early,
            "penalty_fraction": penalty_fraction,
            "claimable_after_penalty": round(preview_after_penalty, 8),
        }

    def claim(self, position_id: str) -> StakingPosition:
        position = self.repo.get_position(position_id)
        if not position or position.is_closed:
            raise ValueError("Position not found or closed")
        now = datetime.now(timezone.utc)
        rewards = self._pending_rewards(position, now)
        position.claimed_rewards += rewards
        position.last_claim_time = now
        self.repo.save_position(position)
        return position

    def withdraw(self, position_id: str) -> StakingPosition:
        position = self.repo.get_position(position_id)
        if not position or position.is_closed:
            raise ValueError("Position not found or closed")
        now = datetime.now(timezone.utc)
        pool = self.repo.get_pool(position.pool_id)
        pending = self._pending_rewards(position, now)

        elapsed_total_days = self._elapsed_days(position.start_time, now)
        early = elapsed_total_days < pool.min_lock_days
        penalty = pool.early_exit_penalty if early else 0.0
        claimable = pending * (1 - penalty)

        position.claimed_rewards += claimable
        position.last_claim_time = now
        position.is_closed = True
        position.closed_time = now
        self.repo.save_position(position)
        return position


