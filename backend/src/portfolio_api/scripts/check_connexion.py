import asyncio
from pymongo import AsyncMongoClient
from portfolio_api.core.config import get_settings


async def main():
    settings = get_settings()

    mongo_client = AsyncMongoClient(settings.mongo_url)
    await mongo_client[settings.mongo_db].command("ping")
    print(f"MongoDB connecté (base : {settings.mongo_db})")
    await mongo_client.close()


if __name__ == "__main__":
    asyncio.run(main())
