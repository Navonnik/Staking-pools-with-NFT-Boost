from datetime import timedelta

from app.services.staking_service import StakingService


def test_apr_and_boost_and_penalty():
    s = StakingService()
    pool = s.create_pool(
        name="T",
        base_apr=0.10,
        min_lock_days=10,
        early_exit_penalty=0.5,
        rarity_multipliers={"common": 1.0, "rare": 2.0},
    )
    pos = s.stake(pool.id, owner="alice", amount=1000.0, nft_rarity="rare")

    # Симулируем ~18 дней спустя
    pos.last_claim_time = pos.last_claim_time - timedelta(days=18)
    preview = s.preview_rewards(pos.id)
    # 18/365 * 0.10 * 2.0 * 1000 = ~9.86
    assert 9.7 < preview["pending_rewards"] < 10.1
    # Не ранний выход (elapsed_total_days >= 10)
    assert preview["early_exit"] is False


def test_early_exit_penalty_applied():
    s = StakingService()
    pool = s.create_pool(
        name="T2",
        base_apr=0.20,
        min_lock_days=30,
        early_exit_penalty=0.5,
        rarity_multipliers={"common": 1.0},
    )
    pos = s.stake(pool.id, owner="bob", amount=1000.0, nft_rarity="common")

    # Прошло 10 дней — ранний выход относительно min_lock_days=30
    pos.last_claim_time = pos.last_claim_time - timedelta(days=10)
    pos.start_time = pos.start_time - timedelta(days=10)
    preview = s.preview_rewards(pos.id)

    # pending = 1000 * 0.20 * (10/365) ~ 5.479
    assert 5.0 < preview["pending_rewards"] < 6.0
    assert preview["early_exit"] is True
    # После штрафа 50% ~ 2.74 - 3.0
    assert 2.5 < preview["claimable_after_penalty"] < 3.2


