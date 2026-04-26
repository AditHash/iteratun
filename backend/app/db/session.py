from prisma import Prisma

# Single shared Prisma client for the whole app.
# Prisma manages its own connection pool internally.
db = Prisma()


async def connect():
    await db.connect()


async def disconnect():
    await db.disconnect()
