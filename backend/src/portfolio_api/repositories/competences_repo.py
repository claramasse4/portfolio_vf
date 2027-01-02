from pymongo.asynchronous.database import AsyncDatabase


class CompetenceRepository:
    def __init__(self, mongo_db: AsyncDatabase):
        self.collection = mongo_db["competences"]
        self.personnes = mongo_db["personne"]
        self.projets = mongo_db["projets"]

    async def get_all_mongo(self) -> list[dict]:
        cursor = self.collection.find({}, {"_id": 0}).sort("ordre_affichage", 1)
        return await cursor.to_list(length=None)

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

    async def get_stats_par_categorie_mongo(self) -> list[dict]:
        pipeline = [
            {
                "$group": {
                    "_id": "$categorie",
                    "total": {"$sum": 1},
                    "competences": {"$push": {"slug": "$slug", "nom": "$nom"}},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "categorie": "$_id",
                    "total": 1,
                    "competences": 1,
                }
            },
            {"$sort": {"total": -1, "categorie": 1}},
        ]
        cursor = await self.collection.aggregate(pipeline)
        return await cursor.to_list(length=None)

    async def get_usages_mongo(self, slug: str) -> list[dict]:
        usages: list[dict] = []
        projects = await self.projets.find(
            {"skills_slugs": slug}, {"_id": 0, "slug": 1, "titre": 1}
        ).to_list(length=None)
        usages.extend(
            {"type": "Projet", "ref": project["slug"], "titre": project["titre"]}
            for project in projects
        )

        people = await self.personnes.find({}, {"_id": 0}).to_list(length=None)
        for person in people:
            if slug in person.get("competences", []):
                usages.append(
                    {"type": "Profil", "ref": person["slug"], "titre": person["titre"]}
                )
            for experience in person.get("experiences", []):
                if slug in experience.get("competences", []):
                    usages.append(
                        {
                            "type": "Expérience",
                            "ref": experience["id"],
                            "titre": experience["poste"],
                        }
                    )
            for formation in person.get("formations", []):
                if slug in formation.get("competences", []):
                    usages.append(
                        {
                            "type": "Formation",
                            "ref": formation["id"],
                            "titre": formation["diplome"],
                        }
                    )
        return usages
