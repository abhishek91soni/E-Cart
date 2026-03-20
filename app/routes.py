from .app import app

app.include_router(fastapi_users.get_auth_router(auth_backend), prefix="/auth/jwt", tags=["Auth"])
app.include_router(fastapi_users.get_register_router(UserRead,UserCreate,auth_backend), prefix="/auth", tags=["Auth"])
app.include(fastapi_users.get_reset_password_router(),prefix="/auth", tags=["Auth"])
app.include_router(fastapi_users.get_verify_ruter(),prefix="/auth", tags=["Auth"])
app.include_router(fastapi_users.get_users_router(UserRead, UserCreate),prefix="/users", tags=["Users"])
