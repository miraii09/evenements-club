# US-01 — S'inscrire à un événement

En tant qu'étudiant, je veux m'inscrire à un événement avec mon numéro d'inscription
afin d'y participer sans passer par le local du club.

**Exigences liées :** REQ-F-01, REQ-F-02, REQ-F-05, REQ-F-06, REQ-F-09, REQ-F-11, REQ-F-18, RM-01, RM-03, RM-04, RM-05, RM-06, RM-07, RM-08, RM-09, RM-11, RM-13, RM-14, RM-20, RM-21

## Exemples

Situation (lundi 30 novembre 2026, 10h00 ; semestre du 15 septembre 2026 au 31 janvier 2027 ; inscriptions fermées 48 h avant le début). Chaque exemple part de cette situation, sauf indication de date.

Événements :

- **A** — Atelier Python : jeudi 3 décembre 2026, 14h00 · capacité 10 · 9 confirmés (1 place libre)
- **B** — Conférence IA : vendredi 4 décembre 2026, 16h00 · capacité 10 · complet · liste d'attente : Sarra (membre), puis Omar (non-membre)
- **C** — Sortie Carthage : samedi 5 décembre 2026, 09h00 · capacité 10 · complet · liste d'attente : 19 non-membres
- **D** — Atelier Robotique : samedi 5 décembre 2026, 14h00 · capacité 10 · complet · liste d'attente : 20 non-membres
- **E** — Atelier Arduino : mardi 1er décembre 2026, 09h00 · inscriptions fermées depuis le dimanche 29 novembre, 09h00
- **F** — Conférence Data : lundi 8 février 2027, 10h00 · capacité 50 · places libres
- **G** — Atelier Git : jeudi 3 décembre 2026, 15h00 · capacité 30 · places libres

Étudiants :

- **Ali** : non-membre, aucune inscription
- **Yassine** : membre, aucune inscription
- **Karim** : non-membre, déjà confirmé à A
- **Salma** : non-membre, inscrite à 2 événements à venir
- **Mehdi** : non-membre, inscrit à 3 événements à venir
- **Lina** : non-membre, 1 absence ce semestre
- **Nour** : non-membre, 2 absences ce semestre (5 octobre et 9 novembre)

| # | Demande | Décision | Règle | Code HTTP |
|----|---------------------------------------------------------|-------------|------------------------------------------------|-----------|
| 1 | Ali s'inscrit à A | Acceptée : confirmée | RM-20, RM-21 : il reste une place | 201 |
| 2 | Ali s'inscrit à B (complet) | Acceptée : en attente, rang 3 | RM-06 : ordre d'arrivée | 201 |
| 3 | Yassine (membre) s'inscrit à B | Acceptée : en attente, rang 2 ; Omar passe au rang 3 | RM-07, RM-08 : un membre passe devant les non-membres | 201 |
| 4 | Yassine (membre) s'inscrit à C (19 en attente) | Acceptée : en attente, rang 1 ; les autres passent aux rangs 2 à 20 | RM-08, RM-09 : la liste atteint 20 | 201 |
| 5 | Ali s'inscrit à C (19 en attente) | Acceptée : en attente, rang 20 | RM-05 : limite atteinte, pas dépassée | 201 |
| 6 | Ali s'inscrit à D (20 en attente) | Refusée | RM-05 : la 21e demande est refusée | 409 |
| 7 | Yassine (membre) s'inscrit à D (20 en attente) | Refusée | RM-09 : un membre ne fait sortir personne | 409 |
| 8 | Karim s'inscrit à A (déjà confirmé) | Refusée | RM-04 : une seule fois par événement | 409 |
| 9 | Ali s'inscrit à E (inscriptions fermées) | Refusée | RM-11 : fermé 48 h avant | 409 |
| 10 | Ali s'inscrit à A le mardi 1er décembre à 13h59 | Acceptée | RM-11 : encore ouvert | 201 |
| 11 | Ali s'inscrit à A le mardi 1er décembre à 14h00 | Refusée | RM-11 : à 14h00 précises, c'est fermé | 409 |
| 12 | Salma (2 événements à venir) s'inscrit à A | Acceptée : 3e événement | RM-03 : limite atteinte, pas dépassée | 201 |
| 13 | Mehdi (3 événements à venir) s'inscrit à A | Refusée | RM-03 : un 4e événement | 409 |
| 14 | Lina (1 absence) s'inscrit à A | Acceptée | RM-13 : seuil de 2 absences non atteint | 201 |
| 15 | Nour (2 absences) s'inscrit à A | Refusée | RM-13 : bloquée jusqu'à la fin du semestre | 409 |
| 16 | Nour s'inscrit à F le lundi 1er février 2027 | Acceptée | RM-13, RM-14 : nouveau semestre | 201 |
| 17 | Numéro d'inscription « ZZ-0000 » (inconnu) s'inscrit à A | Refusée | RM-01 : pas un étudiant de la faculté | 400 |
| 18 | Demande sans numéro d'inscription pour A | Refusée | RM-01 : le numéro est obligatoire | 400 |
| 19 | Karim (confirmé à A, jeudi 14h00) s'inscrit à G (jeudi 15h00) | À confirmer | Question ouverte 1 | 201 si l'hypothèse est retenue |

Pourquoi 400 ou 409 : **400** quand la demande elle-même est fausse (numéro absent ou inconnu) ; **409** quand la demande est correcte mais l'état actuel l'empêche (liste pleine, déjà inscrit, inscriptions fermées, limite de 3 événements, absences). Une même demande peut donc recevoir 409 aujourd'hui et 201 demain, jamais 400 puis 201 sans changer la demande.

## Critères d'acceptation
- [ ] Étant donné que l'atelier Python (A) a 9 confirmés sur 10 places, quand Ali s'inscrit à A, alors son inscription est confirmée immédiatement.
- [ ] Étant donné que la conférence IA (B) est complète avec Sarra (membre) puis Omar (non-membre) en attente, quand Ali s'inscrit à B, alors il est placé sur la liste d'attente au rang 3 et il voit son rang.
- [ ] Étant donné que la conférence IA (B) est complète avec Sarra (membre) puis Omar (non-membre) en attente, quand Yassine (membre) s'inscrit à B, alors il est placé au rang 2 et Omar passe au rang 3.
- [ ] Étant donné que l'atelier Robotique (D) a 20 personnes en attente, quand Ali s'inscrit à D, alors l'inscription est refusée et un message indique que la liste d'attente est pleine.
- [ ] Étant donné que Nour a 2 absences ce semestre (5 octobre et 9 novembre), quand elle s'inscrit à A, alors l'inscription est refusée et un message indique qu'elle est bloquée jusqu'à la fin du semestre.
- [ ] Étant donné que A a lieu le jeudi 3 décembre à 14h00, quand Ali s'inscrit le mardi 1er décembre à 14h00, alors l'inscription est refusée et un message indique que les inscriptions sont fermées.
- [ ] Étant donné que Mehdi est inscrit ou en attente sur 3 événements à venir, quand il s'inscrit à A, alors l'inscription est refusée et un message indique la limite de 3 événements.

## Questions ouvertes
- Ligne 19 : le client ne donne pas la durée des événements. Un étudiant peut-il être inscrit à deux événements qui se chevauchent ? Hypothèse en attendant : oui, aucune règle ne l'interdit.
- Après une désinscription, quel rang reçoit l'étudiant qui se réinscrit ? Hypothèse : celui d'une nouvelle demande, selon l'ordre d'arrivée.
- Lignes 17 et 18 : comment vérifie-t-on qu'un numéro d'inscription appartient à un étudiant de la faculté ? Hypothèse : liste des étudiants fournie par la faculté.
