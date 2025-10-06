from __future__ import annotations

from pydantic import BaseModel, Field


class PoolCreateRequest(BaseModel):
    name: str
    base_apr: float = Field(gt=0)
    min_lock_days: int = Field(ge=0)
    early_exit_penalty: float = Field(ge=0, le=1)
    rarity_multipliers: dict[str, float]


class PoolResponse(BaseModel):
    id: str
    name: str
    base_apr: float
    min_lock_days: int
    early_exit_penalty: float
    rarity_multipliers: dict[str, float]

    @staticmethod
    def from_domain(pool) -> "PoolResponse":
        return PoolResponse(
            id=pool.id,
            name=pool.name,
            base_apr=pool.base_apr,
            min_lock_days=pool.min_lock_days,
            early_exit_penalty=pool.early_exit_penalty,
            rarity_multipliers=pool.rarity_multipliers,
        )


