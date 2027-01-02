from pymongo.asynchronous.database import AsyncDatabase


class PersonneRepository:
    def __init__(self, mongo_db: AsyncDatabase):
        self.collection = mongo_db["personne"]
        self.projets = mongo_db["projets"]
        self.competences = mongo_db["competences"]

    async def get_all_mongo(self) -> list[dict]:
        cursor = self.collection.find({}, {"_id": 0})
        return await cursor.to_list(length=100)

    async def get_by_slug_mongo(self, slug: str) -> dict | None:
        return await self.collection.find_one({"slug": slug}, {"_id": 0})

    async def insert_mongo(self, document: dict) -> None:
        await self.collection.insert_one(document)

    async def replace_by_slug_mongo(self, slug: str, document: dict) -> bool:
        result = await self.collection.replace_one({"slug": slug}, document)
        return result.matched_count > 0

    async def update_by_slug_mongo(self, slug: str, changes: dict) -> bool:
        result = await self.collection.update_one({"slug": slug}, {"$set": changes})
        return result.matched_count > 0

    async def delete_by_slug_mongo(self, slug: str) -> bool:
        result = await self.collection.delete_one({"slug": slug})
        return result.deleted_count > 0

    async def has_project_references_mongo(self, slug: str) -> bool:
        profile = await self.get_by_slug_mongo(slug)
        if profile is None:
            return False
        context_ids = [
            context["id"]
            for context in profile.get("formations", []) + profile.get("experiences", [])
            if context.get("id")
        ]
        return (
            await self.projets.find_one(
                {
                    "$or": [
                        {"personne_slugs": slug},
                        {"contexte_id": {"$in": context_ids}},
                    ]
                },
                {"_id": 1},
            )
            is not None
        )

    async def get_missing_competences_mongo(self, profile: dict) -> list[str]:
        references = set(profile.get("competences", []))
        references.update(profile.get("competences_transversales", []))
        for context in profile.get("formations", []) + profile.get("experiences", []):
            references.update(context.get("competences", []))
        if not references:
            return []
        known = await self.competences.find(
            {"slug": {"$in": list(references)}}, {"_id": 0, "slug": 1}
        ).to_list(length=None)
        return sorted(references - {item["slug"] for item in known})
