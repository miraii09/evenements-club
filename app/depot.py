"""Couche Dépôt : lit et enregistre les données (SQLite). Aucune règle métier ici."""
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime

from app.modeles import CONFIRMEE, EN_ATTENTE, Etudiant, Evenement, Inscription

TABLES = """
CREATE TABLE IF NOT EXISTS etudiants (numero TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS cotisations (
    etudiant TEXT NOT NULL REFERENCES etudiants(numero),
    annee    TEXT NOT NULL,
    PRIMARY KEY (etudiant, annee));
CREATE TABLE IF NOT EXISTS evenements (
    code     TEXT PRIMARY KEY,
    titre    TEXT NOT NULL,
    debut    TEXT NOT NULL,
    capacite INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS inscriptions (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,  -- donne l'ordre d'arrivée
    etudiant     TEXT NOT NULL REFERENCES etudiants(numero),
    evenement    TEXT NOT NULL REFERENCES evenements(code),
    statut       TEXT NOT NULL,
    date_demande TEXT NOT NULL,
    pointage     TEXT NOT NULL DEFAULT 'non pointé',
    UNIQUE (etudiant, evenement));
"""


def texte(date):
    """Format fixe : les dates enregistrées se comparent comme du texte."""
    return date.strftime("%Y-%m-%dT%H:%M:%S")


class Depot:
    def __init__(self, fichier="club.db"):
        self.base = sqlite3.connect(fichier, check_same_thread=False, isolation_level=None)
        self.base.execute("PRAGMA foreign_keys = ON")
        self.base.executescript(TABLES)
        self.verrou = threading.RLock()

    @contextmanager
    def transaction(self):
        """Tout est enregistré, ou rien ; une seule transaction à la fois."""
        with self.verrou:
            self.base.execute("BEGIN IMMEDIATE")
            try:
                yield
            except BaseException:
                self.base.execute("ROLLBACK")
                raise
            self.base.execute("COMMIT")

    # --- Lire ---

    def lire_etudiant(self, numero, maintenant, annee):
        if not self.base.execute(
                "SELECT 1 FROM etudiants WHERE numero = ?", (numero,)).fetchone():
            return None
        membre = self.base.execute(
            "SELECT 1 FROM cotisations WHERE etudiant = ? AND annee = ?",
            (numero, annee)).fetchone() is not None
        absences = self.base.execute(
            "SELECT e.debut FROM inscriptions i JOIN evenements e ON e.code = i.evenement "
            "WHERE i.etudiant = ? AND i.pointage = 'absent'", (numero,)).fetchall()
        a_venir = self.base.execute(
            "SELECT COUNT(*) FROM inscriptions i JOIN evenements e ON e.code = i.evenement "
            "WHERE i.etudiant = ? AND e.debut > ?", (numero, texte(maintenant))).fetchone()[0]
        return Etudiant(numero, membre,
                        [datetime.fromisoformat(debut) for (debut,) in absences], a_venir)

    def lire_evenement(self, code):
        ligne = self.base.execute(
            "SELECT code, titre, debut, capacite FROM evenements WHERE code = ?",
            (code,)).fetchone()
        if ligne is None:
            return None
        return Evenement(ligne[0], ligne[1], datetime.fromisoformat(ligne[2]), ligne[3])

    def est_inscrit(self, numero, evenement):
        return self.base.execute(
            "SELECT 1 FROM inscriptions WHERE etudiant = ? AND evenement = ?",
            (numero, evenement)).fetchone() is not None

    def compter_confirmes(self, evenement):
        return self.base.execute(
            "SELECT COUNT(*) FROM inscriptions WHERE evenement = ? AND statut = ?",
            (evenement, CONFIRMEE)).fetchone()[0]

    def lire_attente(self, evenement, annee):
        """La liste d'attente dans l'ordre d'arrivée des demandes."""
        lignes = self.base.execute(
            "SELECT i.etudiant, c.etudiant IS NOT NULL FROM inscriptions i "
            "LEFT JOIN cotisations c ON c.etudiant = i.etudiant AND c.annee = ? "
            "WHERE i.evenement = ? AND i.statut = ? ORDER BY i.id",
            (annee, evenement, EN_ATTENTE)).fetchall()
        return [Inscription(numero, evenement, EN_ATTENTE, bool(membre))
                for numero, membre in lignes]

    # --- Enregistrer ---

    def ajouter_etudiant(self, numero, cotisation=None):
        self.base.execute("INSERT INTO etudiants VALUES (?)", (numero,))
        if cotisation:
            self.base.execute("INSERT INTO cotisations VALUES (?, ?)", (numero, cotisation))

    def ajouter_evenement(self, code, titre, debut, capacite):
        self.base.execute("INSERT INTO evenements VALUES (?, ?, ?, ?)",
                          (code, titre, texte(debut), capacite))

    def enregistrer(self, numero, evenement, statut, date_demande, pointage="non pointé"):
        self.base.execute(
            "INSERT INTO inscriptions (etudiant, evenement, statut, date_demande, pointage) "
            "VALUES (?, ?, ?, ?, ?)",
            (numero, evenement, statut, texte(date_demande), pointage))
