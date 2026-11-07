# Sujet 6 — Club universitaire : cadrage et questions pour le client

Équipe : Almia Nour, Tasnim Hssen, Ranime Jandouby

**Contexte donné :** club scientifique de la faculté (ateliers, conférences, sorties), environ 150 membres, 6 organisateurs, un trésorier, un président.

## 0. Référentiel de la demande

| N° | Phrase de la demande |
|---|---|
| P1 | Le club scientifique veut une plateforme pour ses ateliers, ses conférences et ses sorties. |
| P2 | Les étudiants doivent pouvoir s'inscrire aux événements sans passer par le local du club. |
| P3 | Les organisateurs doivent pouvoir gérer les événements et les participants. |
| P4 | Le trésorier encaisse les cotisations des membres. |
| P5 | Le président veut suivre la participation aux activités du club. |
| P6 | Il ne faut pas dépasser le nombre de places, et les étudiants doivent être prévenus quand une place se libère. |
| P7 | Nos membres doivent passer avant les autres. |
| P8 | Trop d'inscrits ne viennent pas et privent les autres d'une place : il faut que cela ait des conséquences. |
| P9 | Les organisateurs veulent connaître la liste définitive des participants plusieurs jours à l'avance. |
| P10 | Les étudiants voudraient pouvoir s'inscrire jusqu'à la dernière minute. |
| P11 | La plateforme doit être simple et moderne. |

## 1. Cadrage

### Problème métier

> Le club universitaire cherche à simplifier l'inscription aux événements en respectant le nombre de places et d'éviter que des places restent inutilisées quand des inscrits ne viennent pas.

« Une plateforme » (P1) est une solution, pas le problème. Que l'inscription passe aujourd'hui par le local n'est qu'une déduction de P2 : c'est une **hypothèse**, reprise en QC-01.

### Parties prenantes

| Partie prenante | Statut | Attente |
|---|---|---|
| Étudiants (membres et autres) | Explicite (P2) | S'inscrire facilement, être prévenus quand une place se libère. |
| Membres du club environ 150 | Explicite (P7) | Être prioritaires. |
| Organisateurs (6) | Explicite (P3, P9) | Gérer événements et participants, avoir une liste définitive à l'avance. |
| Trésorier | Explicite (P4) | Encaisser les cotisations. |
| Président | Explicite (P5) | Suivre la participation. |
| Intervenants / conférenciers | Non citée | Peut-être concernés par les effectifs. |
| Faculté / gestion des locaux | Non citée | Peut-être concernée par les lieux et les capacités. |

### Objectifs (valeurs non fournies = [à valider])

- **OBJ-01** — Réduire le taux d'inscrits absents par événement de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.
- **OBJ-02** — Augmenter le taux d'occupation des places des événements de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.
- **OBJ-03** — Réduire le temps nécessaire à un étudiant pour s'inscrire de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.
- **OBJ-04** — Réduire la confusion concernant les moyens et l'endroit permettant l'inscription aux événements de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.
- **OBJ-05** — Augmenté la fiabilité et la précision des analyses statistiques et des études relatives à la participation aux activités du club de **[valeur actuelle à mesurer]** à **[valeur cible à valider]** d'ici **[délai à valider]**.

### Connu / supposé / inconnu

| Élément | Catégorie |---------------------------------------------------------------   Source  ---------- |
|-----------------------------------------------------------------------------------------------------------|
| Inscription des étudiants aux événements, sans passer par le local | Dans le périmètre | P2 |
| Gestion des événements et des participants par les organisateurs | Dans le périmètre, **à préciser** | P3 |
| Suivi de la participation par le président | Dans le périmètre, **à préciser** | P5 |
| Cotisations encaissées par le trésorier | Dans le périmètre, **à préciser** (« encaisse » ?) | P4 |
| Respect du nombre de places | Règle métier | P6 |
| Notification quand une place se libère | Règle métier | P6 |
| Priorité des membres | Règle métier, **à préciser** | P7 |
| Conséquences pour les absents | Règle métier, **à préciser** | P8 |
| Liste définitive plusieurs jours avant | Règle métier / contrainte, **à préciser** | P9 |
| Inscription possible jusqu'à la dernière minute | Souhait des étudiants, **en tension avec P9** | P10 |
| Simple et moderne | Qualité, **non mesurable** | P11 |
| Les étudiants ont déjà un compte ou un identifiant | **Hypothèse** | à valider (QC-03) |
| Le statut de « membre » dépend de la cotisation payée | **Hypothèse** | à valider (QC-02, QC-28) |
| Paiement en ligne des cotisations | **Hors périmètre initial** : on ne dit rien du moyen de paiement | à valider (QC-27) |
|-----------------------------------------------------------------------------------------------------------------|
## 2. Questions pour le client


### A. Qui s'inscrit, et comment (P2, P7)

| ID | Question | Source |
|---|---|---|---|
| QC-01 | Comment l’inscription aux événements se passe-t-elle actuellement, et quels problèmes précis cela cause-t-il (temps perdu, erreurs, absences) ? | P2 |
| QC-02 | Qu'est-ce qu'un « membre » : inscription au club, cotisation à jour, année universitaire en cours ? | P7 |
| QC-03 | Comment identifie-t-on un étudiant ou un membre (compte à créer) ? | P2 |
| QC-04 | Les non-membres (autres étudiants, externes) peuvent-ils s'inscrire ? À tous les événements ou seulement à certains ? | P2, P7 |
| QC-05 | Un étudiant peut-il inscrire une autre personne que lui (un ami qui n’est pas dans le club, par exemple) ? | P2 |
| QC-06 | Un étudiant peut-il annuler son inscription ? Jusqu'à quand ? | P2 |

### B. Événements et organisateurs (P1, P3)

| ID | Question | Source |
|---|---|---|---|
| QC-07 | « Gérer les événements » : créer, modifier, annuler, publier, clôturer , Quelles opérations exactement ? | P3 |
| QC-08 | « Gérer les participants » : voir la liste, inscrire ou retirer quelqu'un à la main, valider, exporter ? | P3 |
| QC-09 | Les ateliers, conférences et sorties ont-ils des règles différentes (capacité, inscription, prix) ? | P1 |
| QC-10 | Qui peut créer un événement : les 6 organisateurs ? Chacun voit-il les événements des autres ? | P3 |

### C. Places, liste d'attente, priorité (P6, P7)

| ID | Question | Source |
|---|---|---|---|
| QC-11 | Qui fixe le nombre de places d'un événement ? Peut-il changer après l'ouverture des inscriptions ? | P6 |
| QC-12 | Quand une place se libère, qui est prévenu : Selon quel ordre, le premier de la liste d'attente ou tous ? | P6 |
| QC-14 | De combien de temps dispose la personne prévenue pour confirmer ? Que se passe-t-il si elle ne répond pas ? | P6 |
| QC-15 | Par quel moyen faut-il prévenir les étudiants ? | P6 |
| QC-16 | La priorité des membres s'applique-t-elle (a) à l'ouverture des inscriptions, (b) à la liste d'attente seulement, (c) peut-elle remplacer un non-membre déjà inscrit ? | P7 |
| QC-17 | Y a-t-il un nombre de places par défaut réservé aux membres ? | P7 |

### D. Absences et conséquences (P8)

| ID | Question | Source |
|---|---|---|---|
| QC-18 | Comment constate-t-on qu'un inscrit « n'est pas venu » (pointage à l'entrée) ? | P8 |
| QC-19 | Quelles conséquences souhaitez-vous (avertissement, suspension des inscriptions, perte de priorité, autre) ? À partir de combien d'absences ? | P8 |
| QC-20 | À partir de quand une annulation est-elle « trop tardive » et compte-t-elle comme une absence ? | P6, P8 |
| QC-21 | Les conséquences sont-elles les mêmes pour les membres et les non-membres ? | P7, P8 |
| QC-22 | Qui peut lever une conséquence appliquée à un étudiant, et au bout de combien de temps prend-elle fin ? | P8 |

### E. Clôture et dernière minute (P9, P10)

| ID | Question | Source |
|---|---|---|---|
| QC-23 | « Plusieurs jours à l'avance » : combien de jours ? Est-ce identique pour tous les types d'événement ? | P9 |
| QC-24 | Après la liste définitive, les étudiants peuvent-ils encore s'inscrire (P10) ? Dans quelles conditions : places restantes, désistements, liste d'attente ? | P9, P10 |
| QC-25 | Après la liste définitive, une place libérée est-elle réattribuée, et à qui ? | P6, P9 |
| QC-26 | Les organisateurs doivent-ils être prévenus des changements après la liste définitive ? | P9 |

### F. Cotisations (P4)

| ID | Question | Source |
|---|---|---|---|
| QC-27 | « Encaisse » : la plateforme doit-elle faire payer en ligne, ou seulement enregistrer des paiements faits au local ? | P4 |
| QC-28 | Montant et durée de validité d'une cotisation ? Le statut de membre dépend-il du paiement ? Que se passe-t-il à l'expiration ? | P4, P7 |
| QC-29 | De quoi le trésorier a-t-il besoin (liste des cotisants, relances, bilans) ? | P4 |

### G. Suivi par le président (P5)

| ID | Question | Source |
|---|---|---|---|
| QC-30 | Quels indicateurs de participation (inscrits, présents, absents, par événement, par période, par membre) ? | P5 |

### H. Qualités et contexte (P11)

| ID | Question | Source |
|---|---|---|---|
| QC-32 | « Simple » : quel indicateur retenir (temps pour s'inscrire, nombre d'étapes, utilisable sans explication)? | P11 |
| QC-33 | « Moderne » : que signifie-t-il concrètement pour le club ? Des exemples de ce que vous appréciez ? | P11 |
| QC-34 | Depuis quels appareils la plateforme doit-elle être utilisée ? | P11 |
| QC-35 | Une même personne peut-elle cumuler plusieurs rôles (par exemple organisateur et membre, président et organisateur) ? | P3, P4, P5 |
| QC-36 | Quelles données personnelles sont collectées et qui peut les voir ? | — |

## 3. Premières exigences (uniquement ce que la demande dit)

| ID | Exigence | Type | Source | Statut |
|---|---|---|---|---|
| REQ-F-01 | Le système doit permettre à un étudiant de s'inscrire à un événement sans passer par le local du club. | F | P2 | Initiale |
| REQ-F-02 | Le système doit empêcher qu'un événement dépasse son nombre de places. | F | P6 | Initiale |
| REQ-F-03 | Le système doit prévenir un étudiant lorsqu'une place se libère. | F | P6 | Initiale (canal, ordre et délai : QC-13 à QC-15) |
| REQ-F-04 | Le système doit permettre au président de suivre la participation aux activités. | F | P5 | À raffiner (QC-30) |
| REQ-NF-01 | Le système doit être simple à utiliser. | NF | P11 | Non vérifiable (QC-32) |
