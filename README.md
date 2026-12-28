# TP 10 DevOps :Lab pratique : Docker Compose – Déploiement d’une application multi-conteneurs

## Lancer le projet

Copier `.env.example` dans `.env` et renseigner `POSTGRES_PASSWORD` avec un mot de passe local avant le premier démarrage.

```bash
docker compose config -q
docker compose up --build -d --wait
docker compose ps
docker compose logs -f api
```

| Service | Accès |
| --- | --- |
| Web via Nginx | [localhost:8080](http://localhost:8080) |
| API Flask | [Accueil](http://localhost:5000/) · [Version PostgreSQL](http://localhost:5000/data) · [Nouvelle route](http://localhost:5000/hello) |
| PostgreSQL | `db:5432` sur le réseau Docker uniquement |



![Réponse de la route /data](captures/api.png)

## Tester la persistance

```bash
docker compose exec db psql -U postgres -c "CREATE TABLE IF NOT EXISTS test(id SERIAL PRIMARY KEY, name TEXT);"
docker compose exec db psql -U postgres -c "INSERT INTO test(name) VALUES ('Docker');"
docker compose down
docker compose up -d --wait
docker compose exec db psql -U postgres -c "SELECT * FROM test;"
```


