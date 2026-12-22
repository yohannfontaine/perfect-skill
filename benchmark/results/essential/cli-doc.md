# snapdb

Save and restore snapshots of a PostgreSQL database.

## Install

Requires Python 3.10 or later.

```bash
pip install snapdb
```

## Use

Set the database to connect to:

```bash
export DATABASE_URL=postgres://user:password@localhost/mydb
```

Save a snapshot, then restore it by name:

```bash
snapdb save before-migration
snapdb restore before-migration
```

**Warning:** `restore` overwrites the current database without asking for confirmation.
