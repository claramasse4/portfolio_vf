# Contribuer au portfolio

Les contenus publics sont maintenus dans les fichiers JSON du dossier `data/`.
Valider les données et lancer les tests depuis `backend/` :

```powershell
uv run python -m portfolio_api.scripts.seed
uv run pytest -q
```

Le seed remplace les collections du portfolio dans la base MongoDB configurée.
Ne pas y charger de détails professionnels confidentiels ni de coordonnées qui
n’ont pas vocation à être publiques.
