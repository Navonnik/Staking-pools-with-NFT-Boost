from __future__ import annotations

from pydantic import BaseModel, Field


class StakeCreateRequest(BaseModel):
    pool_id: str
    owner: str
    amount: float = Field(gt=0)
    nft_rarity: str


class StakeActionResponse(BaseModel):
    position_id: str


class RewardPreviewResponse(BaseModel):
    pending_rewards: float
    early_exit: bool
    penalty_fraction: float
    claimable_after_penalty: float


