from fastapi import APIRouter, HTTPException

from app.schemas.pool import PoolCreateRequest, PoolResponse
from app.schemas.stake import (
    StakeCreateRequest,
    StakeActionResponse,
    RewardPreviewResponse,
)
from app.services.staking_service import StakingService


router = APIRouter()
service = StakingService()


@router.post("/pools", response_model=PoolResponse)
def create_pool(req: PoolCreateRequest):
    pool = service.create_pool(
        name=req.name,
        base_apr=req.base_apr,
        min_lock_days=req.min_lock_days,
        early_exit_penalty=req.early_exit_penalty,
        rarity_multipliers=req.rarity_multipliers,
    )
    return PoolResponse.from_domain(pool)


@router.get("/pools", response_model=list[PoolResponse])
def list_pools():
    return [PoolResponse.from_domain(p) for p in service.list_pools()]


@router.post("/stake", response_model=StakeActionResponse)
def stake(req: StakeCreateRequest):
    try:
        position = service.stake(
            pool_id=req.pool_id,
            owner=req.owner,
            amount=req.amount,
            nft_rarity=req.nft_rarity,
        )
        return StakeActionResponse(position_id=position.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/rewards/preview", response_model=RewardPreviewResponse)
def rewards_preview(position_id: str):
    preview = service.preview_rewards(position_id)
    return RewardPreviewResponse(**preview)


@router.post("/rewards/claim", response_model=StakeActionResponse)
def claim(position_id: str):
    position = service.claim(position_id)
    return StakeActionResponse(position_id=position.id)


@router.post("/withdraw", response_model=StakeActionResponse)
def withdraw(position_id: str):
    position = service.withdraw(position_id)
    return StakeActionResponse(position_id=position.id)


