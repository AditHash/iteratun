from prisma.models import User
from app.db.session import db


async def get_or_create_user(
    auth0_sub: str,
    email: str,
    name: str,
    avatar_url: str,
) -> User:
    # Try to find existing user by their Auth0 subject ID
    user = await db.user.find_unique(where={"auth0Sub": auth0_sub})

    if user:
        # Update profile fields in case they changed in Auth0
        user = await db.user.update(
            where={"auth0Sub": auth0_sub},
            data={"email": email, "name": name, "avatarUrl": avatar_url},
        )
        return user

    # First time login — create a new user record
    user = await db.user.create(
        data={"auth0Sub": auth0_sub, "email": email, "name": name, "avatarUrl": avatar_url}
    )
    return user
