"""Test de base fourni. Ajoutez vos propres tests (repositories avec mocks, routes avec httpx)."""

from fastapi.testclient import TestClient

from portfolio_api.core.config import Settings
from portfolio_api.main import app
from portfolio_api.models import Competence, Personne, Projet
from portfolio_api.scripts.seed import check_references, load_member_files


def test_health():
    with TestClient(app) as client:
        r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_mongodb_defaults_are_isolated_from_shared_project():
    settings = Settings(_env_file=None)

    assert settings.mongo_url == "mongodb://localhost:27019"
    assert settings.mongo_db == "portfolio_final"


def test_portfolio_data_validates_and_references_resolve():
    competences = [Competence(**item).model_dump() for item in load_member_files("competences")]
    personnes = [Personne(**item).model_dump() for item in load_member_files("personne")]
    projets = [Projet(**item).model_dump() for item in load_member_files("projets")]

    check_references(competences, personnes, projets)
    assert len(personnes) == 1
    assert personnes[0]["langues"][0]["nom"] == "Anglais"
    assert personnes[0]["centres_interet"]
    assert any(formation["ecole"] == "AFOCAL" for formation in personnes[0]["formations"])
    assert any(
        experience["debut"] == "2025-09"
        for experience in personnes[0]["experiences"]
        if experience["structure"] == "Renault Group"
    )


def test_write_routes_are_documented_and_require_bearer_authentication():
    paths = app.openapi()["paths"]
    writable_paths = {
        "/api/personnes": {"post"},
        "/api/personnes/{slug}": {"put", "patch", "delete"},
        "/api/competences": {"post"},
        "/api/competences/{slug}": {"put", "patch", "delete"},
        "/api/projets": {"post"},
        "/api/projets/{slug}": {"put", "patch", "delete"},
    }

    for path, methods in writable_paths.items():
        assert methods.issubset(paths[path])
        for method in methods:
            assert paths[path][method]["security"] == [{"HTTPBearer": []}]

    for path, operations in paths.items():
        if path.startswith(("/api/projets", "/api/competences", "/api/personnes")):
            assert set(operations).issubset({"get", "post", "put", "patch", "delete"})
