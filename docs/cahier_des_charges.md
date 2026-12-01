# Cahier des charges

## Nom du projet

StageMaster2

## Contexte

Les étudiants de Master 2 doivent trouver un stage de fin d'études.

Les offres sont souvent dispersées entre plusieurs plateformes.
L'objectif est de proposer un espace collaboratif où les utilisateurs
peuvent consulter et publier des opportunités.

## Objectifs

Créer une application web permettant :

- la consultation des offres ;
- la publication des offres ;
- l'agrégation éditoriale d'offres issues de sources spécialisées, notamment la SFBI ;
- la gestion des comptes utilisateurs ;
- l'administration du contenu.

## Agrégation des offres

Le catalogue centralise deux origines d'offres :

- **Offres partenaires** : soumises depuis la plateforme par un partenaire authentifié.
- **Offres externes** : saisies par un administrateur à partir d'une annonce
  repérée sur une source publique spécialisée, notamment la SFBI.

Chaque offre indique son origine et sa source. Une offre externe doit inclure
le lien vers l'annonce originale afin d'assurer la traçabilité. Les offres
externes ne sont pas importées automatiquement : leur contenu est retranscrit
par un administrateur, puis reste en attente jusqu'à sa validation. Seules les
offres validées apparaissent dans le catalogue public.

Cette agrégation complète les contributions des partenaires ; elle ne les
remplace pas et ne copie pas automatiquement le contenu des sites sources.

## Public cible

- Étudiants de Master 2
- Alumni
- Entreprises
- Responsables pédagogiques

## Contraintes

- Interface simple
- Responsive
- Sécurisée
- Basée sur Django