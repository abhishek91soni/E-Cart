from fastapi import FastAPI
import uvicorn

from .middleware.cors_mid import add_cors_middleware
from .routes.user_routes import router as user_router
from .routes.product_routes import router as product_router
from .routes.cart_routes import router as cart_router
from .routes.order_routes import router as order_router
from .routes.address_routes import router as address_router

def create_app():
    app = FastAPI()

    # Middleware
    add_cors_middleware(app)

    # Routers
    app.include_router(user_router)
    app.include_router(product_router)
    app.include_router(cart_router)
    app.include_router(order_router)
    app.include_router(address_router)

    return app

app = create_app()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)