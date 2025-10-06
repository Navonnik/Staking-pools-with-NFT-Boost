from __future__ import annotations

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Staking Pools"


settings = Settings()


