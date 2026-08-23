from fastapi import FastAPI

from routes.inventory_routes import router


app = FastAPI(
    title="Inventory API",
    description="API for fetching inventory details between two dates",
    version="1.0.0"
)


app.include_router(router)