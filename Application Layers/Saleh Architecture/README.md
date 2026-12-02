# Clean Architecture — Users (multi-DB)

Python sample of **Clean / Hexagonal Architecture** with swappable relational backends.

## Layer map

```
presentation  →  application  →  domain
                      ↑
               infrastructure
```

| Layer | Role |
|---|---|
| `domain/` | Pure entities (`User`) — no frameworks |
| `application/` | Ports (`IUserRepository`) + use cases (`CreateUser`) |
| `presentation/` | FastAPI HTTP adapter |
| `infrastructure/` | Data sources, dialect SQL, mappers, repository adapter |

## Dependency rule

Outer layers depend inward. Domain has **zero** imports from other layers. Infrastructure implements application interfaces.

## Run (SQLite by default)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export DB_DRIVER=sqlite
export SQLITE_PATH=data/app.db
uvicorn main:app --reload
```

Create a user:

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H 'Content-Type: application/json' \
  -d '{"email":"ada@example.com","name":"Ada Lovelace"}'
```

## Switch database

```bash
# PostgreSQL
export DB_DRIVER=postgres
export POSTGRES_HOST=localhost POSTGRES_PORT=5432
export POSTGRES_DB=app POSTGRES_USER=postgres POSTGRES_PASSWORD=secret
pip install psycopg2-binary

# MySQL
export DB_DRIVER=mysql
export MYSQL_HOST=localhost MYSQL_PORT=3306
export MYSQL_DB=app MYSQL_USER=root MYSQL_PASSWORD=secret
pip install PyMySQL
```

## Architecture HTML reference

Open the interactive diagram:

`.archify/architecture-saleh-layers-20261202-024141/saleh-architecture-layers.html`
