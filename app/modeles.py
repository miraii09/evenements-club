"""Les objets échangés entre les couches (voir docs/models/domaine.drawio.png)."""
from dataclasses import dataclass
from datetime import datetime

CONFIRMEE = "confirmée"
EN_ATTENTE = "en attente"


@dataclass
class Demande:
    numero_etudiant: str | None
    evenement: str | None


@dataclass
class Etudiant:
    numero: str
    membre: bool                 # cotisation de l'année payée (RM-07)
    absences: list[datetime]     # dates des événements où il a été pointé absent
    inscriptions_a_venir: int    # confirmées ou en attente


@dataclass
class Evenement:
    code: str
    titre: str
    debut: datetime
    capacite: int


@dataclass
class Inscription:
    numero_etudiant: str
    evenement: str
    statut: str
    membre: bool = False
    rang: int | None = None      # seulement si l'inscription est en attente
