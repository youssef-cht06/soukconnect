from __future__ import annotations

import re
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from soukconnect.panier import Panier

_CODE_PATTERN = re.compile(r"^[A-Z0-9]{3,20}$")


class CodePromoInvalide(ValueError):
    """Exception levée lorsqu'un code promo est invalide, expiré ou inapplicable."""


class CodePromo:
    def __init__(
        self,
        code: str,
        pourcentage: Decimal | int | float | str,
        expire_le: date | None = None,
        montant_minimum: Decimal | int | float | str | None = None,
    ) -> None:
        normalise = code.strip().upper()
        if not _CODE_PATTERN.fullmatch(normalise):
            raise ValueError("Code promo invalide.")

        pct = Decimal(str(pourcentage))
        if pct <= Decimal("0") or pct > Decimal("50"):
            raise ValueError("Pourcentage de remise hors limites.")

        self.code = normalise
        self.pourcentage = pct
        self.expire_le = expire_le
        self.montant_minimum = (
            Decimal(str(montant_minimum)) if montant_minimum is not None else None
        )

    def remise(
        self,
        montant: Decimal | int | float | str,
        date_reference: date | None = None,
    ) -> Decimal:
        if (
            self.expire_le is not None
            and date_reference is not None
            and date_reference > self.expire_le
        ):
            raise CodePromoInvalide("Code promo expiré.")

        montant_dec = Decimal(str(montant))
        if self.montant_minimum is not None and montant_dec < self.montant_minimum:
            raise CodePromoInvalide("Montant minimum non atteint.")

        valeur = (montant_dec * self.pourcentage) / Decimal("100")
        return valeur.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class RemiseCodePromo:
    def __init__(
        self,
        code_promo: CodePromo,
        date_reference: date | None = None,
    ) -> None:
        self.code_promo = code_promo
        self.date_reference = date_reference

    def _resoudre_montant(
        self,
        cible: Panier | Decimal | int | float | str | None = None,
        sous_total: Decimal | int | float | str | None = None,
    ) -> Decimal:
        if sous_total is not None:
            return Decimal(str(sous_total))
        if isinstance(cible, Panier):
            if hasattr(cible, "sous_total") and callable(cible.sous_total):
                return Decimal(str(cible.sous_total()))
            if hasattr(cible, "total") and callable(cible.total):
                return Decimal(str(cible.total()))
        if cible is not None:
            return Decimal(str(cible))
        return Decimal("0")

    def calculer(
        self,
        cible: Panier | Decimal | int | float | str | None = None,
        sous_total: Decimal | int | float | str | None = None,
        date_reference: date | None = None,
    ) -> Decimal:
        montant = self._resoudre_montant(cible, sous_total)
        date_ref = date_reference if date_reference is not None else self.date_reference
        return self.code_promo.remise(montant, date_ref)

    def appliquer(
        self,
        montant: Decimal | int | float | str,
        date_reference: date | None = None,
    ) -> Decimal:
        montant_dec = Decimal(str(montant))
        date_ref = date_reference if date_reference is not None else self.date_reference
        reduction = self.code_promo.remise(montant_dec, date_ref)
        return (montant_dec - reduction).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def calculer_remise(
        self,
        cible: Panier | Decimal | int | float | str | None = None,
        sous_total: Decimal | int | float | str | None = None,
        date_reference: date | None = None,
    ) -> Decimal:
        return self.calculer(cible, sous_total, date_reference)

    def montant_remise(
        self,
        cible: Panier | Decimal | int | float | str | None = None,
        sous_total: Decimal | int | float | str | None = None,
        date_reference: date | None = None,
    ) -> Decimal:
        return self.calculer(cible, sous_total, date_reference)

    def __call__(
        self,
        cible: Panier | Decimal | int | float | str | None = None,
        sous_total: Decimal | int | float | str | None = None,
        date_reference: date | None = None,
    ) -> Decimal:
        return self.calculer(cible, sous_total, date_reference)
