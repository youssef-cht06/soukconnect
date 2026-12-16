"""Le panier : ce que le client s'apprête à commander."""

from __future__ import annotations

from decimal import Decimal

from soukconnect.client import Client
from soukconnect.exceptions import StockInsuffisant
from soukconnect.produit import Produit, verifier_quantite


class LignePanier:
    """Un produit et sa quantité dans le panier."""

    def __init__(self, produit: Produit, quantite: int):
        verifier_quantite(quantite)
        self.produit = produit
        self.quantite = quantite

    def sous_total(self) -> Decimal:
        return self.produit.prix * self.quantite

    def __repr__(self) -> str:
        return f"LignePanier({self.produit.sku!r}, quantite={self.quantite})"


class Panier:
    """Le panier d'un client.

    Le panier vérifie la disponibilité mais ne réserve pas le stock :
    la réservation a lieu quand la commande est passée.
    """

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}  # clé : SKU du produit

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: Produit) -> int:
        """Quantité de ce produit dans le panier (0 s'il n'y est pas)."""
        ligne = self._lignes.get(produit.sku)
        return ligne.quantite if ligne is not None else 0

    def ajouter(self, produit: Produit, quantite: int = 1) -> None:
        """Ajoute ou cumule ; lève StockInsuffisant si le total dépasse le stock."""
        verifier_quantite(quantite)
        nouvelle_quantite = self.quantite_de(produit) + quantite
        if nouvelle_quantite > produit.stock:
            raise StockInsuffisant(produit.sku, nouvelle_quantite, produit.stock)
        if produit.sku in self._lignes:
            self._lignes[produit.sku].quantite = nouvelle_quantite
        else:
            self._lignes[produit.sku] = LignePanier(produit, nouvelle_quantite)

    def retirer(self, produit: Produit, quantite: int | None = None) -> None:
        """Retire une quantité, ou toute la ligne si quantite vaut None ; KeyError si absent."""
        if produit.sku not in self._lignes:
            raise KeyError(f"Produit absent du panier : {produit.sku!r}")
        if quantite is None:
            del self._lignes[produit.sku]
            return
        verifier_quantite(quantite)
        ligne = self._lignes[produit.sku]
        if quantite >= ligne.quantite:
            del self._lignes[produit.sku]
        else:
            ligne.quantite -= quantite

    def changer_quantite(self, produit: Produit, quantite: int) -> None:
        verifier_quantite(quantite)
        if quantite > produit.stock:
            raise StockInsuffisant(produit.sku, quantite, produit.stock)
        if produit.sku in self._lignes:
            self._lignes[produit.sku].quantite = quantite
        else:
            self._lignes[produit.sku] = LignePanier(produit, quantite)

    def nombre_articles(self) -> int:
        return sum(ligne.quantite for ligne in self._lignes.values())

    def sous_total(self) -> Decimal:
        return sum((ligne.sous_total() for ligne in self._lignes.values()), Decimal("0"))

    def est_vide(self) -> bool:
        return len(self._lignes) == 0

    def vider(self) -> None:
        self._lignes.clear()
