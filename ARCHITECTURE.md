# Architecture du portfolio

## Choix des bases

Le portfolio utilise MongoDB seul. Les besoins principaux sont de restituer un profil, un parcours, des compétences et des projets : ils s’expriment simplement avec des documents JSON. Neo4j n’est pas nécessaire pour ces fonctionnalités ; les projets similaires sont classés par nombre de compétences partagées dans MongoDB et dans le service API.

```mermaid
flowchart LR
    F["Frontend HTML / CSS / JavaScript"] -->|"HTTP JSON"| API["API FastAPI"]
    API --> M[("MongoDB")]
```

## Collections

### `personne`

Un document par profil, identifié par un `slug` unique. Les expériences et formations sont imbriquées, car elles sont consultées avec le profil et leur nombre reste borné. Le document contient également l’accroche, la localisation, les préférences de travail, les coordonnées publiques, la disponibilité, les compétences transversales, les langues, les informations complémentaires et les centres d’intérêt.

### `competences`

Référentiel des compétences techniques et transversales. Chaque compétence possède un slug stable, un nom, une catégorie et un ordre d’affichage. Les profils, expériences, formations et projets référencent ces compétences par slug.

### `projets`

Un document par projet, identifié par un slug unique. Il porte son descriptif public, ses liens, ses médias éventuels et ses slugs de compétences. `contexte_id` permet de relier un projet à une expérience ou formation du profil.

## Validation et chargement

Les fichiers dans `data/` sont validés avec les modèles Pydantic du backend. Le seed contrôle les slugs en double et les références aux profils, compétences et contextes avant d’écrire dans MongoDB. Les collections ont un index unique sur `slug`.

Les textes de projets professionnels publiés doivent se limiter à des informations communicables. Les coordonnées du téléphone ne sont pas présentes dans les données publiques.
