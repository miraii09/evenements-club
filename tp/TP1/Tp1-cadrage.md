# TP1 — Cadrage du projet

Équipe : Almia Nour, Tasnime Hssan , Ranim Jandouby
3BIS1 

**Référentiel de la demande client**

| N° | Phrase de la demande |
|---|---|
| P1 | L'université souhaite disposer d'une application permettant aux enseignants de réserver facilement des salles. |
| P2 | Les enseignants doivent pouvoir consulter les salles disponibles et effectuer une réservation. |
| P3 | L'administration souhaite également pouvoir consulter les réservations et gérer les salles. |
| P4 | L'application doit être simple à utiliser et accessible depuis un ordinateur ou un téléphone. |
| P5 | Le système doit éviter les problèmes de réservation d'une même salle par plusieurs enseignants. |

## 1. Vision

### Problème métier (Q1)

> Les enseignants n'ont pas de moyen simple de connaître les salles disponibles, ce qui empéche l'université de la bonne gestion des reservations des salles.

**Phrase qui décrit déjà une solution :« L'université souhaite disposer d'*une application… ». Une application est un moyen possible, pas le problème. Le problème est la difficulté à voir les disponibilités et le risque de conflits.

### Parties prenantes (Q2)

| Partie prenante |       Statut   |                                             Intérêt                               |
|-------------|--------------------|-----------------------------------------------------------------------------------|
| Enseignants | Explicite (P1, P2) | Consulter les salles disponibles et réserver facilement.                          |
| Administration | Explicite (P3) | Consulter les réservations et gérer les salles.                                    |
| Service informatique | Non citée (potentielle) | Exploiter, maintenir et sécuriser le système.                       |
| Direction / responsables des salles | Non citée (potentielle) | Meilleure utilisation des salles, moins de conflits. |
| Étudiants | Non citée | Cours tenus dans la bonne salle                                                              |
| Clubs Universitaires | Non citée | Organisation des événements universitaires dans la bonne salle                    |                   

### Objectifs (Q3)

> **OBJ-01** — Augmenté La simplification d'identification des salles disponibles de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.

> **OBJ-02** — Réduire le nombre de conflits de réservation (même salle, plusieurs enseignants) de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.

### Objectif le plus difficile à mesurer (Q4)

« Simple à utiliser » (P4). « Simple » est subjectif et n'a ni indicateur ni cible. Il faudrait choisir un indicateur avec le client (temps pour réserver, nombre d'étapes, taux de réussite lors d'un test utilisateur) puis fixer la cible avec lui.

---

## 2. Périmètre

### Tableau connu / supposé / inconnu (Q5)

| Élément | Catégorie | Source ou « à valider » |
|---|---|---|
| Consulter les salles disponibles | Dans le périmètre | P2 |
| Effectuer une réservation (enseignant) | Dans le périmètre | P2 |
| Administration : consulter les réservations | Dans le périmètre | P3 |
| Administration : gérer les salles | Dans le périmètre, **à préciser** (« gérer » est ambigu) | P3 |
| Accès depuis un ordinateur | Contrainte | P4 |
| Accès depuis un téléphone | Contrainte | P4 |
| Simple à utiliser | Contrainte de qualité, **non mesurable en l'état** | P4 |
| Éviter qu'une même salle soit réservée par plusieurs enseignants | Règle métier / contrainte | P5 |
| Chaque enseignant possède déjà un compte universitaire | **Hypothèse** | à valider |
| Une réservation porte sur un créneau horaire | **Hypothèse** | à valider |
| Mode d'authentification (compte existant, autre ?) | **Point ouvert** (suite de l'hypothèse sur le compte) | à valider |
| Annulation / modification d'une réservation, et par qui | **Point ouvert** | à valider |
| Validation de la réservation par l'administration ou confirmation immédiate | **Point ouvert** | à valider |
| Réservation par d'autres acteurs (étudiants, clubs, organismes externes) | **Point ouvert** | à valider |

### Élément hors périmètre (Q6)

**réservation par les étudiants ou les clubs**,On ne l'exclut pas, on la classe en point ouvert.

---

## 3. Exigences

### Tableau des exigences (Q7)

| ID | Exigence | Type (F / NF) | Source |
|---|---|---|---|
| REQ-F-01 | Le système doit permettre à un enseignant de consulter la liste des salles. | F | P2 |
| REQ-F-02 | Le système doit permettre à un enseignant d'effectuer la réservation d'une salle disponible. | F | P2 |
| REQ-F-03 | Le système doit permettre à l'administration de consulter les réservations. | F | P3 |
| REQ-F-04 | Le système doit empêcher la réservation d'une même salle par plusieurs enseignants. | F | P5 |
| REQ-NF-01 | Le système doit être accessible depuis un ordinateur ou un téléphone. | NF | P4 |


### Critique de REQ-F-06 et REQ-NF-02 (Q8)

| Exigence de l'autre équipe | Problème | point ouvert |
|---|---|---|
| **REQ-F-06** — Le système doit permettre à l'administration de gérer les salles. | « Gérer » est ambigu et regroupe plusieurs idées : l'exigence n'est pas vérifiable. | **Point ouvert** : quelles opérations l'administration doit-elle pouvoir faire sur les salles ? |
| **REQ-NF-02** — L'application doit être accessible depuis un ordinateur **et** un smartphone. | « Ou » est devenu « et », « téléphone » est devenu « smartphone », « système » est devenu « application ». | « Le système doit être accessible depuis un ordinateur ou un téléphone. » **Point ouvert** : faut-il les deux à la fois ? |

### « Simple à utiliser » (Q9)

**Pourquoi ce n'est pas vérifiable.** « Simple » est subjectif, non quantifié, et aucun indicateur ne permet de dire qu'il est atteint ou non.

**Questions pour le client**:
- Un utilisateur débutant peut-il effectuer une réservation sans demander d'aide ?
- Quel temps maximal est acceptable pour effectuer une réservation ?
- Combien d'étapes au maximum souhaitez-vous ?
- Le système doit-il permettre une interaction via un écran tactile, une commande vocale, ou les deux ?
- La commande vocale doit-elle être disponible pour toutes les fonctionnalités ou uniquement pour certaines actions?
- Souhaitez-vous que les utilisateurs puissent annuler ou modifier une réservation facilement ?
- Le système doit-il afficher des messages clairs en cas d'erreur ?

---

## 4. Analyse IA

### Tableau de classement (Q10)

| N° | Proposition IA | Décision | Justification (preuve dans la demande ?) |
|---|---|---|---|
| 1 | Définir précisément un conflit de réservation | Acceptée | P5 parle bien de conflit ; ce qui le constitue n'est pas défini (créneau exact ? chevauchement ?). |
| 2 | Authentification / compte universitaire (SSO/LDAP) | À valider | La demande ne dit rien sur l'identification. Ne pas imposer SSO/LDAP ; point ouvert. |
| 3 | Annulation et modification | À valider | Plausible mais absent de la demande ; point ouvert. |
| 4 | « Gérer les salles » à préciser | Acceptée | P3 : ambiguïté directement présente dans le texte. |
| 5 | Notifications e-mail + rappel 24 h | Rejetée (comme exigence) | Fonction et délai inventés ; au mieux une question. |
| 6 | Validation administrative | À valider | Rien ne dit si la réservation est automatique ou approuvée. |
| 7 | Réservation par les clubs étudiants | Rejetée (comme exigence) | Acteur inventé ; au mieux un point ouvert. |
| 8 | Application mobile native iOS/Android | Rejetée | Choix technique non demandé ; P4 demande seulement l'accès depuis un téléphone. |
| 9 | Capacité et équipements des salles | À valider | Pertinent mais non spécifié ; point ouvert. |
| 10 | Règles de réservation (durée, horaires, limites) | À valider | Questions métier légitimes mais absentes de la demande. |
| 11 | Paiement / facturation des externes | Rejetée | Aucun support dans la demande. |
| 12 | « Simple à utiliser » non mesurable | Acceptée | P4 : problème réel ; indicateur et cible à fixer avec le client. |

### Proposition plausible mais inventée (Q11)

**Proposition n°8 : tableau de bord administratif avec statistiques d'utilisation des salles.**

*Pourquoi elle est convaincante :*
- Elle permet à l'administration d'avoir une vision globale de l'utilisation des salles.
- Elle facilite le suivi des réservations.
- Elle peut aider à identifier les salles les plus utilisées.

*Pourquoi elle est dangereuse si on l'accepte sans vérification :*
- Elle ajoute une nouvelle fonctionnalité au projet.
- Elle nécessite de définir les statistiques à calculer.
- Elle augmente le temps de développement et de test.
- Le client n'a jamais demandé explicitement un tableau de bord statistique.

### Ambiguïté relevée par l'IA (Q12)

* Réponse possible : l'IA a relevé la **gestion des indisponibilités des salles.**. L'IA a relevé un point que nous n'avions pas suffisamment précisé : que se passe-t-il lorsqu'une salle est temporairement indisponible (travaux, maintenance ou événement universitaire) ? Nous avions pensé à empêcher les doubles réservations, mais nous n'avions pas distingué une salle déjà réservée d'une salle qui ne peut pas être réservée pour une raison administrative.

---

## Traçabilité minimale

| Besoin métier | Objectif | Exigence initiale | Source |
|---|---|---|---|
| Difficulté à connaître les disponibilités | OBJ-01 | REQ-F-01, REQ-F-02 | P2 |
| Conflits de réservation | OBJ-02 | REQ-F-04 | P5 |
| Suivi par l'administration | — | REQ-F-03 | P3 |
| Accès multi-appareils | — | REQ-NF-01 | P4 |
