from fastapi import FastAPI

from routers.routers import router as car_router

import asyncio

app = FastAPI(title="Fast Car API", description="Testando", version="0.1.0")

app.include_router(car_router)

