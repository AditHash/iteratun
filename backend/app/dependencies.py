from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from prisma.models import User
from app.middleware.auth_middleware import verify_token
from app.services.auth_service import get_or_create_user

bearer_scheme = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> User:
    # 1. Validate the JWT from the Authorization header
    payload = await verify_token(credentials.credentials)

    auth0_sub = payload.get("sub", "")
    email = payload.get("email", "")
    name = payload.get("name", "")
    avatar_url = payload.get("picture", "")

    if not auth0_sub:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")

    # 2. Upsert user in DB and return
    return await get_or_create_user(auth0_sub, email, name, avatar_url)
