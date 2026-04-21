from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "udnamacmijfdnvmdvjdjkvfkdskd"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_delta: timedelta):
    to_encode = data.copy()
    to_encode.update({"exp": datetime.utcnow() + expires_delta})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)