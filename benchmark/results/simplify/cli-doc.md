# snapdb

snapdb is a command-line tool that saves and restores snapshots of a PostgreSQL database.

## Install

Requires Python 3.10 or later and a PostgreSQL database.

```bash
pip install snapdb
```

## Configure

Set `DATABASE_URL` to the database you want to snapshot:

```bash
export DATABASE_URL=postgres://user:password@localhost/mydb
```

## Use

Save a snapshot under a name:

```bash
snapdb save before-migration
```

Restore it:

```bash
snapdb restore before-migration
```

**Warning:** `restore` overwrites the current database without asking for confirmation.
