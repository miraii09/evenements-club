# US-10 — Pointer les présents

En tant qu'organisateur, je veux pointer les présents le jour de mon événement
afin que les absences soient comptées.

**Exigences liées :** REQ-F-16, RM-16, RM-18

## Critères d'acceptation
- [ ] Étant donné que Rania organise l'atelier Python (jeudi 3 décembre), quand elle pointe Karim présent le jeudi 3 décembre, alors Karim est marqué présent.
- [ ] Étant donné que la conférence IA (B) est organisée par un autre organisateur, quand Rania essaie de pointer un présent à B, alors le pointage est refusé.
- [ ] Étant donné que l'atelier Python a lieu le jeudi 3 décembre, quand Rania essaie de pointer le mercredi 2 décembre, alors le pointage est refusé : il se fait le jour même.

## Questions ouvertes
- Moment de l'attribution des absences après le pointage : voir `docs/exigences.md`, question ouverte n° 5. Ne bloque pas le pointage.
