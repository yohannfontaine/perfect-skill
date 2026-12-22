# Réunion du 12 mars : migration de la base de données

L'équipe a décidé de migrer de PostgreSQL 12 vers PostgreSQL 16 **le samedi 5 avril à 22 h**. Le service sera indisponible pendant environ 2 heures. PostgreSQL 12 ne reçoit plus de correctifs de sécurité depuis novembre 2024.

**Attention :** l'extension PostGIS doit être mise à jour avant la migration, sinon les données géographiques seront illisibles.

## Actions

- Karim teste la restauration de la sauvegarde avant le 28 mars.
- Léa prévient les clients de l'interruption avant le 1er avril.
