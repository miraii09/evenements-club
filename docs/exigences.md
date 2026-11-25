# Exigences — version 2

Sources : la demande initiale (P1 à P11, voir `docs/questions-client.md`) et les réponses du client (R1 à R14, voir `docs/responses.md`).

Marques : *(inchangée)*, *(modifiée — R…)*, *(nouvelle — R…)*.

## Exigences fonctionnelles

### Inscription des étudiants

- **REQ-F-01** — Le système doit permettre à un étudiant de la faculté de s'inscrire à un événement avec son numéro d'inscription, sans passer par le local du club. *(modifiée — R1)*
- **REQ-F-02** — Le système doit garantir que le nombre d'inscrits confirmés d'un événement ne dépasse jamais sa capacité. *(modifiée — R4)*
- **REQ-F-03** — Le système doit prévenir un étudiant lorsqu'il obtient une place. *(modifiée — R2, R4 ; le moyen de prévenir reste une question ouverte, R7)*
- **REQ-F-05** — Le système doit confirmer immédiatement l'inscription d'un étudiant s'il reste une place. *(nouvelle — R2)*
- **REQ-F-06** — Le système doit placer un étudiant sur la liste d'attente lorsqu'il n'y a plus de place, et lui indiquer son rang. *(nouvelle — R2)*
- **REQ-F-07** — Le système doit permettre à un étudiant inscrit ou en attente de se désinscrire tant que les inscriptions sont ouvertes. *(nouvelle — R3)*
- **REQ-F-08** — Le système doit attribuer automatiquement la place libérée au premier de la liste d'attente. *(nouvelle — R4)*
- **REQ-F-09** — Le système doit placer un membre sur la liste d'attente après les membres déjà en attente et avant tous les non-membres. *(nouvelle — R8)*
- **REQ-F-10** — Le système doit faire remonter devant tous les non-membres un étudiant en attente qui devient membre. *(nouvelle — R8)*
- **REQ-F-11** — Le système doit fermer les inscriptions, liste d'attente comprise, 48 heures avant le début de l'événement. *(nouvelle — R12)*
- **REQ-F-21** — Le système doit permettre à un étudiant de consulter les événements ouverts aux inscriptions. *(nouvelle — à valider : nécessaire pour s'inscrire, mais absente de la demande et des réponses)*

### Gestion par les organisateurs

- **REQ-F-12** — Le système doit permettre à un organisateur de créer un événement (titre, date, heure, salle, capacité). *(nouvelle — R6)*
- **REQ-F-13** — Le système doit permettre à un organisateur de modifier la date ou la salle de son événement. *(nouvelle — R6)*
- **REQ-F-14** — Le système doit permettre à un organisateur d'annuler son événement. *(nouvelle — R6)*
- **REQ-F-15** — Le système doit permettre à un organisateur de voir les inscrits et la liste d'attente de son événement. *(nouvelle — R6, R10)*
- **REQ-F-16** — Le système doit permettre à un organisateur de pointer les présents le jour de son événement. *(nouvelle — R6)*

### Absences

- **REQ-F-17** — Le système doit attribuer une absence à un inscrit confirmé qui ne vient pas sans s'être désinscrit. *(nouvelle — R3, R9)*
- **REQ-F-18** — Le système doit refuser toute inscription, même en attente, à un étudiant qui a 2 absences dans le semestre en cours. *(nouvelle — R9)*
- **REQ-F-20** — Le système doit permettre au président de retirer une absence pointée par erreur. *(nouvelle — R10)*

### Cotisations et suivi

- **REQ-F-19** — Le système doit permettre au trésorier d'enregistrer la cotisation d'un étudiant. *(nouvelle — R10)*
- **REQ-F-04a** — Le système doit permettre au président de voir, pour chaque événement passé, le nombre d'inscrits confirmés, le nombre de présents et le taux de présence. *(modifiée — R11)*
- **REQ-F-04b** — Le système doit permettre au président de voir, pour chaque semestre, le nombre d'étudiants différents venus au moins une fois. *(modifiée — R11)*
- **REQ-F-04c** — Le système doit permettre à un organisateur de voir ces indicateurs pour ses événements. *(nouvelle — R11)*

## Règles métier

- **RM-01** — Seuls les étudiants de la faculté s'inscrivent, avec leur numéro d'inscription ; les personnes extérieures et les enseignants ne sont pas concernés. *(nouvelle — R1)*
- **RM-02** — Un événement a de 10 à 200 places. *(nouvelle — R5)*
- **RM-03** — Un étudiant est inscrit ou en attente sur 3 événements à venir au plus. *(nouvelle — R5)*
- **RM-04** — Un étudiant est inscrit une seule fois par événement. *(nouvelle — R5)*
- **RM-05** — La liste d'attente compte au plus 20 personnes : la 21e demande est refusée. *(nouvelle — R5)*
- **RM-06** — La liste d'attente suit l'ordre d'arrivée des demandes. *(nouvelle — R4)*
- **RM-07** — Un membre est un étudiant qui a payé la cotisation de l'année ; il devient membre dès que sa cotisation est enregistrée. *(nouvelle — R8, R10)*
- **RM-08** — Un membre se place après les membres déjà en attente, mais avant tous les non-membres. *(nouvelle — R8)*
- **RM-09** — Un membre ne fait sortir personne de la liste d'attente, qui reste limitée à 20 personnes. *(nouvelle — R8)*
- **RM-10** — Un étudiant peut se désinscrire tant que les inscriptions sont ouvertes ; ensuite, s'il ne vient pas, c'est une absence. *(nouvelle — R3)*
- **RM-11** — Les inscriptions ferment 48 heures avant le début de l'événement, liste d'attente comprise ; à l'heure précise, c'est fermé et la liste d'attente ne bouge plus. *(nouvelle — R12)*
- **RM-12** — Seul un inscrit confirmé peut recevoir une absence ; un étudiant resté sur la liste d'attente n'en reçoit jamais. *(nouvelle — R9)*
- **RM-13** — À 2 absences dans un même semestre, l'étudiant ne peut plus s'inscrire, même en attente, jusqu'à la fin du semestre. *(nouvelle — R9)*
- **RM-14** — Les semestres vont du 15 septembre au 31 janvier, puis du 1er février au 30 juin. *(nouvelle — R9)*
- **RM-15** — Un événement qui a des inscrits n'est jamais supprimé. *(nouvelle — R6)*
- **RM-16** — Un organisateur ne gère que ses événements. *(nouvelle — R10)*
- **RM-17** — Seul le président peut retirer une absence pointée par erreur. *(nouvelle — R10)*
- **RM-18** — Le pointage des présents se fait le jour même de l'événement. *(nouvelle — R6)*
- **RM-19** — Le taux de présence est le nombre de présents divisé par le nombre d'inscrits confirmés. *(nouvelle — R11)*
- **RM-20** — Une inscription est confirmée immédiatement s'il reste une place. *(nouvelle — R2)*
- **RM-21** — Le nombre d'inscrits confirmés ne dépasse jamais la capacité de l'événement. *(nouvelle — R4)*
- **RM-22** — Quand un inscrit confirmé se désinscrit, le premier de la liste d'attente prend automatiquement sa place. *(nouvelle — R4)*

## Exigences non fonctionnelles

- **REQ-NF-01** — Le système doit être simple à utiliser. *(inchangée ; non vérifiable en l'état, voir les questions ouvertes)*
- **REQ-NF-02** — Le système doit être moderne. *(inchangée ; non vérifiable en l'état, voir les questions ouvertes)*

## Hors périmètre v1

- Inscription des personnes extérieures et des enseignants — R1
- Modification d'une inscription : on se désinscrit et on se réinscrit — R3
- Suppression d'un événement qui a des inscrits — R6
- Attestations de participation — R14
- Import initial des événements (planning du club) et des membres (cahier du trésorier) : fait au démarrage, en dehors des fonctions décrites ci-dessus — R13

## Questions ouvertes

Pour chaque question, l'hypothèse retenue en attendant la réponse du client.

1. **Moyen de prévenir** un étudiant qui obtient une place (e-mail ou message dans la plateforme) — R7 : pas décidé. *Hypothèse : message visible dans « Mes inscriptions ».*
2. **Durée d'un événement** : R6 ne donne que la date et l'heure de début. Un étudiant peut-il être inscrit à deux événements qui se chevauchent ? *Hypothèse : oui, aucune règle ne l'interdit.*
3. **Désinscription puis réinscription** : quel rang l'étudiant reçoit-il ? *Hypothèse : c'est une nouvelle demande, placée selon l'ordre d'arrivée (membres d'abord).*
4. **Vérification du numéro d'inscription** : comment sait-on qu'un numéro appartient à un étudiant de la faculté (liste fournie, format) ? *Hypothèse : liste des étudiants fournie par la faculté.*
5. **Attribution des absences** : à quel moment une absence est-elle attribuée (fin du pointage, fin de journée) et qui clôt le pointage ? *Hypothèse : à la fin de la journée de l'événement.*
6. **Étudiant bloqué à 2 absences qui a déjà des inscriptions à venir** : sont-elles conservées ? *Hypothèse : oui, conservées.*
7. **Taux de présence** d'un événement sans inscrit confirmé (division par zéro). *Hypothèse : taux non défini, affiché « — ».*
8. **Modification de la date d'un événement qui a des inscrits** : que deviennent les inscrits et la fermeture des inscriptions ? La capacité peut-elle changer ? *Hypothèse : inscrits conservés, fermeture recalculée, capacité fixe.*
9. **Annulation d'un événement** : les inscrits sont-ils prévenus ? *Hypothèse : liée à la question 1.*
10. **Retrait d'une absence** : l'inscription redevient-elle « présent » ? *Hypothèse : l'absence ne compte plus, c'est tout.*
11. **Cotisation de l'année** : année universitaire ? date de fin de validité ? *Hypothèse : valable jusqu'à la fin de l'année universitaire.*
12. **Qui fait l'import initial** (R13), et peut-on encore créer des événements et enregistrer des cotisations ensuite ? *Hypothèse : oui, les fonctions des organisateurs et du trésorier restent actives.*
13. **« Simple » et « moderne »**, appareils à prendre en charge : sans réponse du client. *Hypothèse : aucune, indicateurs à définir avec le client.*
14. **Plusieurs organisateurs par événement** : un événement a-t-il un seul organisateur ? *Hypothèse : un seul.*
