# Réunion du 12 mars : migration de la base de données

Nous migrons de PostgreSQL 12 vers PostgreSQL 16 le **samedi 5 avril à 22 h**. Le service sera interrompu pendant environ 2 heures.

PostgreSQL 12 n'est plus maintenu depuis novembre 2024 et ne reçoit donc plus de correctifs de sécurité.

**Attention :** l'extension PostGIS doit être mise à jour avant la migration, sinon les données géographiques seront illisibles.

## À faire

- **Karim** : tester la restauration de la sauvegarde avant le 28 mars.
- **Léa** : prévenir les clients de l'interruption avant le 1er avril.
- **Responsable à désigner** : mettre à jour PostGIS avant le 5 avril.
