from fastapi import FastAPI

from app.api.routes import router as api_router


app = FastAPI(title="Staking Pools with NFT Boost")


@app.get("/")
def root():
    return {"status": "ok"}


app.include_router(api_router, prefix="/api")


