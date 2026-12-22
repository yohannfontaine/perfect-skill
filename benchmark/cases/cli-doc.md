# 🚀 snapdb — The Ultimate Database Snapshot Solution

Welcome to **snapdb**! We are thrilled to have you here. This comprehensive guide will walk you through everything you need to know to get up and running and unlock the full potential of your database snapshots.

## 📖 Overview

In today's fast-paced development landscape, managing database state is more critical than ever. snapdb is a powerful, robust and intuitive command-line tool that empowers developers to seamlessly save and restore snapshots of a PostgreSQL database.

## ✨ Key Features

- **Save snapshots**: effortlessly save the state of your database.
- **Restore snapshots**: effortlessly restore the state of your database.
- **Developer-friendly**: designed with developers in mind.
- **Lightweight**: a streamlined experience without the bloat.

## 📋 Prerequisites

Before you begin, please ensure that you have the following installed on your machine:

- Python 3.10 or later
- A working terminal
- A PostgreSQL database

## 📦 Installation

Installing snapdb is quick and easy. Simply open your terminal and run the following command:

```bash
pip install snapdb
```

Once the installation is complete, you are ready to go!

## ⚙️ Configuration

snapdb needs to know which database to connect to. To do so, it reads the `DATABASE_URL` environment variable. Set it as follows:

```bash
export DATABASE_URL=postgres://user:password@localhost/mydb
```

## 🎯 Usage

### Saving a snapshot

To save a snapshot, use the `save` command, followed by the name of the snapshot that you would like to save:

```bash
snapdb save before-migration
```

This will save a snapshot named `before-migration`.

### Restoring a snapshot

To restore a snapshot, use the `restore` command, followed by the name of the snapshot that you would like to restore:

```bash
snapdb restore before-migration
```

This will restore the snapshot named `before-migration`. Please note that restoring overwrites the current database without asking for confirmation.

## 💡 Best Practices

- Choose meaningful names for your snapshots.
- Save snapshots regularly.

## 🎉 Conclusion

Congratulations! You now know how to install, configure and use snapdb. We hope that this guide has been helpful. Happy snapshotting!
