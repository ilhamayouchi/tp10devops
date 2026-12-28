# TP 10 DevOps — Docker Compose

Le serveur Node.js interroge l’API Flask, qui exécute `SELECT version()` dans PostgreSQL 15. La page affiche la version obtenue et le nom du conteneur Web qui répond.

Avec `docker run`, chaque service demande sa propre commande. Ici, Compose regroupe les dépendances, le réseau `appnet` et le volume `pgdata` dans [docker-compose.yml](docker-compose.yml).

## Lancer le projet

Copier `.env.example` dans `.env` et renseigner `POSTGRES_PASSWORD` avec un mot de passe local avant le premier démarrage.

```bash
docker compose config -q
docker compose up --build -d --wait
docker compose ps
docker compose logs -f api
```

Quitter le suivi des journaux avec Ctrl+C. Les contrôles de santé permettent à chaque service d’attendre que sa dépendance réponde.

| Service | Accès |
| --- | --- |
| Web via Nginx | [localhost:8080](http://localhost:8080) |
| API Flask | [Accueil](http://localhost:5000/) · [Version PostgreSQL](http://localhost:5000/data) · [Nouvelle route](http://localhost:5000/hello) |
| PostgreSQL | `db:5432` sur le réseau Docker uniquement |

![Application Node.js connectée à Flask et PostgreSQL](captures/web.png)

![Réponse de la route /data](captures/api.png)

## Tester la persistance

```bash
docker compose exec db psql -U postgres -c "CREATE TABLE IF NOT EXISTS test(id SERIAL PRIMARY KEY, name TEXT);"
docker compose exec db psql -U postgres -c "INSERT INTO test(name) VALUES ('Docker');"
docker compose down
docker compose up -d --wait
docker compose exec db psql -U postgres -c "SELECT * FROM test;"
```

La [ligne Docker](captures/volume.txt) reste présente grâce à `pgdata`. La commande `docker compose down --volumes` efface aussi les données.

## Reconstruire et répartir les requêtes

```bash
docker compose build api
docker compose up -d api
docker compose build --no-cache web
docker compose up -d --scale web=3 --wait
docker compose ps
```

Nginx publie seul le port 8080 et répartit les requêtes entre les trois instances. Actualiser la page pour voir l’identifiant changer. Le [test automatisé](.github/workflows/compose.yml) relève les [identifiants sur douze requêtes](captures/instances.txt) et [l’état des services](captures/services.txt).

Utiliser `docker compose stop` puis `docker compose start` pour suspendre et relancer les services. Terminer avec `docker compose down` pour supprimer les conteneurs et le réseau.

[Validation sur GitHub Actions](https://github.com/ilhamayouchi/tp10devops/actions/runs/52306044872) — Les trois instances ont reçu quatre requêtes chacune.
