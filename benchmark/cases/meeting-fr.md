# Résumé de la réunion : migration de la base de données

## Introduction

Ce document a pour objectif de présenter de manière synthétique et structurée les principaux éléments abordés lors de la réunion du 12 mars. Il est important de noter que cette réunion s'inscrit dans une démarche globale d'amélioration continue de notre infrastructure.

## Contexte

Dans un monde où les données jouent un rôle de plus en plus crucial, il est essentiel de disposer d'une base de données performante. Notre base actuelle, PostgreSQL 12, n'est plus maintenue depuis novembre 2024, ce qui signifie concrètement qu'elle ne reçoit plus de correctifs de sécurité.

## Décisions prises

Après de riches échanges, l'équipe a décidé de migrer vers PostgreSQL 16. La migration aura lieu le samedi 5 avril à 22 h. Une interruption de service d'environ 2 heures est à prévoir. Ainsi, le service sera indisponible pendant environ deux heures durant la migration.

## Points d'attention

Il convient de souligner que l'extension PostGIS doit impérativement être mise à jour avant la migration, faute de quoi les données géographiques seront illisibles. Par ailleurs, une bonne communication sera un facteur clé de succès.

## Prochaines étapes

- Karim teste la restauration de la sauvegarde avant le 28 mars.
- Léa prévient les clients de l'interruption avant le 1er avril.
- L'ensemble de l'équipe reste mobilisé pour assurer le succès du projet.

## Conclusion

En conclusion, cette réunion a permis de définir une feuille de route claire. La migration vers PostgreSQL 16 constitue une étape importante qui permettra à l'équipe d'aborder l'avenir avec sérénité.
