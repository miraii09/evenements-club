# evenements-club

Projet de Génie Logiciel — **Sujet 6 : Club universitaire, inscriptions aux événements**.

Équipe : Almia Nour, Tasnim Hssen (3BIS1)

## Contenu du dépôt

| Dossier ou fichier | Rôle |
|---|---|
| `docs/questions-client.md` | Cadrage du sujet et questions envoyées au client (TP1) |
| `docs/responses.md` | Réponses du client (R1 à R14) |
| `docs/exigences.md` | Exigences version 2, règles métier, hors périmètre, questions ouvertes (TP2) |
| `docs/backlog.md` | Product Backlog priorisé (TP2) |
| `docs/stories/` | Une User Story par fichier, US-01 à US-15 (TP2) |
| `docs/adr/` | Décision d'architecture ADR-001 (TP3) |
| `docs/models/` | Cas d'utilisation, modèle du domaine, diagrammes de séquence (TP3) |
| `docs/api/openapi.yaml` | Contrat d'API de trois stories : US-01, US-02, US-04 (TP3) |
| `app/` | Code de US-01 en couches : `api.py`, `service.py`, `depot.py` (TP4) |
| `tests/` | Tests de US-01 : exemples, critères d'acceptation, cas aux limites (TP4) |
| `.github/workflows/tests.yml` | Intégration continue : les tests à chaque envoi (TP4) |
| `tp/` | Réponses aux questions des TP (`tp/TP1/Tp1-cadrage.md`) |

## Traçabilité

Exigence ou règle métier (`docs/exigences.md`) → User Story (`docs/stories/`) → exemples et critères d'acceptation → modèle du domaine → contrat d'API → diagramme de séquence.

## Lancer le projet

```bash
pip install -r requirements.txt
pytest                      # tous les tests
uvicorn app.api:app         # l'API, documentation sur /docs
```

La base `club.db` est vide au premier lancement : l'import des étudiants, des événements et des membres est hors périmètre (R13). Les tests utilisent leur propre base, en mémoire, avec la situation de US-01.
