from app.services.staking_service import StakingService


def run():
    s = StakingService()
    pool = s.create_pool(
        name="Main Pool",
        base_apr=0.12,
        min_lock_days=30,
        early_exit_penalty=0.5,
        rarity_multipliers={
            "common": 1.0,
            "rare": 1.5,
            "legendary": 2.0,
        },
    )
    print("Created pool:", pool)

    pos = s.stake(pool_id=pool.id, owner="0xUser", amount=1000.0, nft_rarity="rare")
    print("Opened position:", pos)


if __name__ == "__main__":
    run()


