# Réunion du 12 mars : migration de la base de données

Notre base actuelle, PostgreSQL 12, ne reçoit plus de correctifs de sécurité depuis novembre 2024. L'équipe a décidé de migrer vers PostgreSQL 16 le samedi 5 avril à 22 h. Le service sera indisponible pendant environ 2 heures.

L'extension PostGIS doit impérativement être mise à jour avant la migration, faute de quoi les données géographiques seront illisibles.

- Karim teste la restauration de la sauvegarde avant le 28 mars.
- Léa prévient les clients de l'interruption avant le 1er avril.
