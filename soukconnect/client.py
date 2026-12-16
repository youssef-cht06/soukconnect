"""Client de la plateforme SoukConnect."""

from __future__ import annotations

import re

_EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[a-z]{2,}$", re.IGNORECASE)


class Client:
    """Représente un client particulier ou professionnel."""

    def __init__(
        self,
        nom: str,
        email: str,
        ville: str,
        est_pro: bool = False,
    ) -> None:
        nom_nettoye = nom.strip()
        if not nom_nettoye:
            raise ValueError("Le nom du client est obligatoire.")

        ville_nettoyee = ville.strip()
        if not ville_nettoyee:
            raise ValueError("La ville du client est obligatoire.")

        email_normalise = email.strip().lower()
        if not _EMAIL_RE.match(email_normalise):
            raise ValueError(f"Adresse e-mail invalide : {email!r}")

        self._nom = nom_nettoye
        self._email = email_normalise
        self._ville = ville_nettoyee
        self._est_pro = bool(est_pro)

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) -> str:
        return self._ville

    def est_pro(self) -> bool:
        return self._est_pro

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Client):
            return NotImplemented
        return self._email == other._email

    def __hash__(self) -> int:
        return hash(self._email)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(nom={self._nom!r}, email={self._email!r}, "
            f"ville={self._ville!r}, est_pro={self._est_pro!r})"
        )
