# snapdb

snapdb saves and restores snapshots of a PostgreSQL database.

## Installation

Requires Python 3.10 or later.

```bash
pip install snapdb
```

Set the database to connect to:

```bash
export DATABASE_URL=postgres://user:password@localhost/mydb
```

## Usage

Save a snapshot named `before-migration`:

```bash
snapdb save before-migration
```

Restore it:

```bash
snapdb restore before-migration
```

**Restoring overwrites the current database without asking for confirmation.**
