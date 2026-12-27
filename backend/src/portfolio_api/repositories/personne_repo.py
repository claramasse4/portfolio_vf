from pymongo.asynchronous.database import AsyncDatabase


class PersonneRepository:
    def __init__(self, mongo_db: AsyncDatabase):
        self.collection = mongo_db["personne"]

    async def get_all_mongo(self) -> list[dict]:
        cursor = self.collection.find({}, {"_id": 0})
        return await cursor.to_list(length=100)

    async def get_by_slug_mongo(self, slug: str) -> dict | None:
        return await self.collection.find_one({"slug": slug}, {"_id": 0})
