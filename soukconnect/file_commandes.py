"""File métier des commandes payées à préparer (FIFO)."""

from __future__ import annotations

from collections import deque

from soukconnect.commande import Commande, StatutCommande
from soukconnect.pile import FileVide


class FileCommandes:
    """Les commandes payées, à préparer dans leur ordre d'arrivée."""

    def __init__(self) -> None:
        self._file: deque[Commande] = deque()

    def ajouter(self, commande: Commande) -> None:
        """Refuse (ValueError) une commande qui n'est pas au statut PAYEE."""
        if commande.statut != StatutCommande.PAYEE:
            raise ValueError(
                f"Seules les commandes payées sont acceptées ({commande.statut.value})"
            )
        self._file.append(commande)

    def prochaine(self) -> Commande:
        """Retire et renvoie la commande arrivée la première ; FileVide si la file est vide."""
        if not self._file:
            raise FileVide("La file de commandes est vide")
        return self._file.popleft()

    def consulter(self) -> Commande | None:
        """La prochaine commande, sans la retirer (None si la file est vide)."""
        if not self._file:
            return None
        return self._file[0]

    def position(self, numero: str) -> int:
        """Rang de la commande (1 = la prochaine) ; KeyError si elle n'est pas dans la file."""
        for rang, commande in enumerate(self._file, start=1):
            if commande.numero == numero:
                return rang
        raise KeyError(f"Commande introuvable dans la file : {numero}")

    def __len__(self) -> int:
        return len(self._file)
