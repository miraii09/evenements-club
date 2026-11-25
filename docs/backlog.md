# Product Backlog

| ID | Titre | Exigences | Priorité | Prêt ? |
|-------|--------------------------------------|---------------------------------------|----------|--------|
| US-01 | S'inscrire à un événement | REQ-F-01, REQ-F-02, REQ-F-05, REQ-F-06, REQ-F-09, REQ-F-11, REQ-F-18 | Must | Oui |
| US-02 | Se désinscrire d'un événement | REQ-F-07 | Must | Oui |
| US-03 | Obtenir automatiquement une place libérée | REQ-F-03, REQ-F-08 | Must | Oui |
| US-10 | Pointer les présents | REQ-F-16 | Must | Oui |
| US-14 | Sanctionner les absences | REQ-F-17, REQ-F-18 | Must | Oui |
| US-04 | Voir mes inscriptions et mon rang | REQ-F-06 | Should | Oui |
| US-05 | Consulter les événements ouverts | REQ-F-21 | Should | Non |
| US-09 | Voir les inscrits et la liste d'attente | REQ-F-15 | Should | Non |
| US-11 | Enregistrer une cotisation | REQ-F-19, REQ-F-10 | Should | Non |
| US-12 | Suivre la participation | REQ-F-04a, REQ-F-04b, REQ-F-04c | Should | Non |
| US-06 | Créer un événement | REQ-F-12 | Could | Non |
| US-07 | Modifier la date ou la salle d'un événement | REQ-F-13 | Could | Non |
| US-08 | Annuler un événement | REQ-F-14 | Could | Non |
| US-13 | Retirer une absence | REQ-F-20 | Could | Non |
| US-15 | Attestations de participation | R14 | Won't | Non |

Non couvertes : aucune exigence fonctionnelle (REQ-F) n'est sans story.

## Justification des priorités

- **Must** (5 stories sur 15) : R13 dit que l'essentiel est « s'inscrire sans dépasser la capacité, avec une liste d'attente juste et des absences sanctionnées ». Ce sont US-01, US-02, US-03 (liste d'attente), US-10 et US-14 (absences).
- **Should** : utiles dès le début, mais la première version peut démarrer sans elles. US-11 est en Should car les membres à jour seront importés depuis le cahier du trésorier (R13).
- **Could** : R13 dit que les événements du semestre seront importés depuis le planning du club ; créer, modifier ou annuler un événement peut donc attendre. US-13 est en Could car il n'intervient qu'en cas d'erreur de pointage.
- **Won't** : US-15, reportée par le client (R14).

## Stories prêtes

Une story est prête si elle a une priorité, au moins 2 critères d'acceptation et aucune question ouverte qui bloque. US-01, US-02, US-03, US-04, US-10 et US-14 sont prêtes. Les autres n'ont pas encore de critères d'acceptation (ou, pour US-05, une fonction à valider auprès du client) : leurs critères seront écrits au prochain raffinement.
