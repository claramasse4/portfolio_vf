# Portfolio de Clara Massé

Portfolio personnel avec un frontend HTML/CSS/JavaScript, une API FastAPI et une seule base MongoDB.

## Démarrer en local

1. Copier `.env.example` vers `.env` à la racine.
2. Démarrer le MongoDB personnel (port `27019`, base `portfolio_final`) et installer les dépendances :

   ```powershell
   just up
   just install
   ```

3. Charger les données JSON et lancer l’API :

   ```powershell
   just seed
   just dev
   ```

   L’API et sa documentation Swagger sont disponibles sur `http://localhost:8000` et `http://localhost:8000/docs`.

4. Dans un autre terminal, servir le frontend :

   ```powershell
   cd frontends/frontend-claramasse4
   python -m http.server 5500
   ```

   Ouvrir `http://localhost:5500`.

## Modifier le contenu

Les documents publics se trouvent dans `data/personne/clara_personne.json`,
`data/competences/clara_competences.json` et `data/projets/clara_projets.json`.
Après modification, relancer `just seed`.

> `just seed` remplace le contenu des collections `personne`, `competences` et `projets` de la base MongoDB configurée. Réserver cette base au portfolio.

Les endpoints de lecture restent publics. Les créations, modifications et suppressions via `/docs` nécessitent une `ADMIN_API_KEY` configurée dans `.env` ; sans cette clé, les opérations d'écriture sont désactivées. Voir [API_ROUTES.md](./API_ROUTES.md) pour la procédure et les règles de suppression. Les détails publiés sur les expériences professionnelles doivent rester non confidentiels et autorisés à la diffusion.

## Structure

- `backend/` : API FastAPI et accès MongoDB.
- `data/` : contenu source au format JSON.
- `frontends/frontend-claramasse4/` : site personnel.
- `docker-compose.yml` : service MongoDB local.

Voir [API_ROUTES.md](./API_ROUTES.md) pour les réponses HTTP et [ARCHITECTURE.md](./ARCHITECTURE.md) pour le modèle de données.
