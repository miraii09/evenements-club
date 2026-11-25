# US-14 — Sanctionner les absences

En tant qu'organisateur, je veux que les inscrits confirmés qui ne viennent pas reçoivent une absence, et qu'à 2 absences dans un semestre ils ne puissent plus s'inscrire
afin de protéger les places des autres étudiants.

**Exigences liées :** REQ-F-17, REQ-F-18, RM-12, RM-13, RM-14

## Critères d'acceptation
- [ ] Étant donné que Nour est confirmée à un événement le 5 octobre et n'est pas pointée présente, quand l'événement est terminé, alors elle reçoit sa première absence.
- [ ] Étant donné que Nour a une absence le 5 octobre et une absence le 9 novembre, quand elle s'inscrit à un événement en décembre, alors l'inscription est refusée : elle est bloquée jusqu'au 31 janvier.
- [ ] Étant donné que Nour a 2 absences (5 octobre et 9 novembre), quand elle s'inscrit à un événement le 1er février, alors l'inscription est acceptée : c'est un nouveau semestre.
- [ ] Étant donné que Omar est resté sur la liste d'attente jusqu'au jour de l'événement, quand l'événement est terminé, alors il ne reçoit aucune absence.

## Questions ouvertes
- Moment de l'attribution des absences et fin du pointage : question ouverte n° 5 de `docs/exigences.md`. Hypothèse : fin de la journée de l'événement.
- Les inscriptions à venir d'un étudiant bloqué sont-elles conservées ? (question ouverte n° 6). Hypothèse : oui.
