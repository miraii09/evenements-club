"""Couche Service : les règles métier de US-01, sans HTTP ni SQL."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from app.modeles import CONFIRMEE, EN_ATTENTE, Demande, Inscription

DELAI_FERMETURE = timedelta(hours=48)   # RM-11
MAX_ABSENCES = 2                        # RM-13
MAX_EVENEMENTS_A_VENIR = 3              # RM-03
MAX_LISTE_ATTENTE = 20                  # RM-05


class RegleNonRespectee(Exception):
    """La demande elle-même est fausse : 400."""


class Conflit(Exception):
    """La demande est correcte, mais l'état actuel l'empêche : 409."""


def heure_de_tunis():
    return datetime.now(ZoneInfo("Africa/Tunis")).replace(tzinfo=None)


def semestre(date):
    """Le semestre d'une date (RM-14), ou None pendant l'été."""
    jour = (date.month, date.day)
    if jour >= (9, 15):
        return (date.year, 1)
    if jour <= (1, 31):
        return (date.year - 1, 1)       # janvier : semestre commencé en septembre
    if jour <= (6, 30):
        return (date.year, 2)
    return None


def annee_universitaire(date):
    """Exemple : "2026-2027". Hypothèse de la question ouverte 11 (exigences.md)."""
    debut = date.year if (date.month, date.day) >= (9, 15) else date.year - 1
    return f"{debut}-{debut + 1}"


class Service:
    def __init__(self, depot, horloge=heure_de_tunis):
        self.depot = depot
        self.horloge = horloge          # remplacée dans les tests pour fixer la date

    def inscrire(self, demande: Demande) -> Inscription:
        """S'inscrire à un événement. Même ordre que sequence-s-inscrire.drawio.png."""
        # 1. Numéro renseigné ?
        numero = (demande.numero_etudiant or "").strip()
        if not numero:
            raise RegleNonRespectee("Le numéro d'inscription est obligatoire (RM-01).")

        maintenant = self.horloge()

        # Une seule demande à la fois : deux étudiants ne prennent pas la même place (RM-21).
        with self.depot.transaction():
            # 2. Lire l'étudiant. Connu ?
            etudiant = self.depot.lire_etudiant(
                numero, maintenant, annee_universitaire(maintenant))
            if etudiant is None:
                raise RegleNonRespectee(
                    f"Le numéro {numero} n'est pas celui d'un étudiant de la faculté (RM-01).")

            # 3. Lire l'événement. Inscriptions ouvertes ?
            evenement = self.depot.lire_evenement(demande.evenement)
            if evenement is None:
                raise RegleNonRespectee(f"L'événement {demande.evenement} n'existe pas.")
            if maintenant >= evenement.debut - DELAI_FERMETURE:
                raise Conflit("Les inscriptions sont fermées : elles ferment 48 heures "
                              "avant le début de l'événement (RM-11).")

            # 4. Déjà inscrit ?
            if self.depot.est_inscrit(numero, evenement.code):
                raise Conflit("Vous êtes déjà inscrit à cet événement (RM-04).")

            # 5. Deux absences dans le semestre ?
            actuel = semestre(maintenant)
            absences = [a for a in etudiant.absences
                        if actuel is not None and semestre(a) == actuel]
            if len(absences) >= MAX_ABSENCES:
                raise Conflit("Vous avez 2 absences : vos inscriptions sont bloquées "
                              "jusqu'à la fin du semestre (RM-13).")

            # 6. Trois événements à venir ?
            if etudiant.inscriptions_a_venir >= MAX_EVENEMENTS_A_VENIR:
                raise Conflit("Vous avez atteint la limite de 3 événements à venir (RM-03).")

            # 7. Place libre ? Liste d'attente pleine ?
            if self.depot.compter_confirmes(evenement.code) < evenement.capacite:
                statut = CONFIRMEE                                      # RM-20, RM-21
            elif len(self.depot.lire_attente(
                    evenement.code, annee_universitaire(maintenant))) < MAX_LISTE_ATTENTE:
                statut = EN_ATTENTE                                     # RM-06
            else:
                # Un membre est refusé comme les autres : il ne fait sortir personne (RM-09).
                raise Conflit("La liste d'attente de cet événement est pleine : "
                              "20 personnes au plus (RM-05).")

            # 8. Enregistrer
            self.depot.enregistrer(numero, evenement.code, statut, maintenant)
            if statut == CONFIRMEE:
                return Inscription(numero, evenement.code, CONFIRMEE, etudiant.membre)
            return next(i for i in self.liste_attente(evenement.code)
                        if i.numero_etudiant == numero)

    def liste_attente(self, evenement: str) -> list[Inscription]:
        """Les membres d'abord (RM-08), puis l'ordre d'arrivée (RM-06), avec les rangs."""
        attente = self.depot.lire_attente(evenement, annee_universitaire(self.horloge()))
        # sorted() garde l'ordre d'arrivée entre deux membres, ou entre deux non-membres.
        attente = sorted(attente, key=lambda inscription: not inscription.membre)
        for rang, inscription in enumerate(attente, start=1):
            inscription.rang = rang
        return attente
