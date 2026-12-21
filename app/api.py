"""Couche API : reçoit la requête HTTP et choisit le code (docs/api/openapi.yaml)."""
from functools import lru_cache

from fastapi import Depends, FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.depot import Depot
from app.modeles import Demande
from app.service import Conflit, RegleNonRespectee, Service

app = FastAPI(title="Inscriptions aux événements du club", version="1.0.0")


class DemandeInscription(BaseModel):
    # Facultatifs ici : c'est le Service qui refuse un numéro absent, avec RM-01 et 400.
    # Sans cela, FastAPI répondrait 422, un code absent du contrat.
    numeroEtudiant: str | None = None
    evenement: str | None = None


class ReponseInscription(BaseModel):
    numeroEtudiant: str
    evenement: str
    statut: str
    rang: int | None = None


class Erreur(BaseModel):
    message: str


@lru_cache
def obtenir_service():
    return Service(Depot())


@app.exception_handler(RegleNonRespectee)
def refus_regle(requete, erreur):
    return JSONResponse(status_code=400, content={"message": str(erreur)})


@app.exception_handler(Conflit)
def refus_conflit(requete, erreur):
    return JSONResponse(status_code=409, content={"message": str(erreur)})


@app.exception_handler(RequestValidationError)
def refus_format(requete, erreur):
    return JSONResponse(status_code=400,
                        content={"message": "Le format de la demande est incorrect."})


@app.post("/inscriptions", status_code=201, response_model=ReponseInscription,
          response_model_exclude_none=True,     # pas de rang si l'inscription est confirmée
          responses={400: {"model": Erreur}, 409: {"model": Erreur}},
          summary="S'inscrire à un événement (US-01)")
def inscrire(corps: DemandeInscription, service: Service = Depends(obtenir_service)):
    inscription = service.inscrire(Demande(corps.numeroEtudiant, corps.evenement))
    return ReponseInscription(numeroEtudiant=inscription.numero_etudiant,
                            evenement=inscription.evenement,
                            statut=inscription.statut, rang=inscription.rang)
