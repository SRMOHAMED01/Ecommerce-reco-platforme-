from fastapi import FastAPI

from .routers import admin, forecast, products, recommendations

app = FastAPI(title="ShelfSignal", version="0.1.0")
app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["recommendations"])
app.include_router(forecast.router, prefix="/api/forecast", tags=["forecast"])
app.include_router(admin.router, prefix="/api/admin", tags=["planning"])


@app.get("/health")
def health():
    return {"status": "ok"}
