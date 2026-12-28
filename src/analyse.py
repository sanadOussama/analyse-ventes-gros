"""Analyse synthétique de ventes en gros : clients, produits, dettes, prévision."""

from __future__ import annotations

import random
from collections import defaultdict

CLIENTS = [f"Client {i:02d}" for i in range(1, 26)]
PRODUCTS = {
    "Tissu coton": (45.0, 0.28),
    "Tissu polyester": (32.0, 0.24),
    "Tissu lin": (78.0, 0.34),
    "Tissu velours": (95.0, 0.38),
    "Tissu satin": (64.0, 0.31),
}


def generate_sales(months: int = 18, seed: int = 5) -> list[dict[str, float | str | int]]:
    rng = random.Random(seed)
    sales: list[dict[str, float | str | int]] = []
    for month in range(1, months + 1):
        season = 1.25 if month % 12 in (3, 4, 9, 10) else 1.0
        for _ in range(rng.randint(90, 150)):
            product = rng.choice(list(PRODUCTS))
            price, margin_rate = PRODUCTS[product]
            quantity = rng.randint(5, 120)
            amount = quantity * price * season
            paid_ratio = rng.choice([1.0, 1.0, 0.7, 0.5, 0.3])
            sales.append(
                {
                    "month": month,
                    "client": rng.choice(CLIENTS),
                    "product": product,
                    "quantity": quantity,
                    "amount": amount,
                    "margin": amount * margin_rate,
                    "debt": amount * (1 - paid_ratio),
                }
            )
    return sales


def summarize(sales: list[dict[str, float | str | int]]) -> dict[str, object]:
    total = sum(float(s["amount"]) for s in sales)
    margin = sum(float(s["margin"]) for s in sales)
    by_client: dict[str, float] = defaultdict(float)
    debt_by_client: dict[str, float] = defaultdict(float)
    by_product: dict[str, float] = defaultdict(float)
    by_month: dict[int, float] = defaultdict(float)
    for sale in sales:
        by_client[str(sale["client"])] += float(sale["amount"])
        debt_by_client[str(sale["client"])] += float(sale["debt"])
        by_product[str(sale["product"])] += float(sale["amount"])
        by_month[int(sale["month"])] += float(sale["amount"])

    last_three = [by_month[m] for m in sorted(by_month)[-3:]]
    forecast = (last_three[0] + 2 * last_three[1] + 3 * last_three[2]) / 6
    return {
        "chiffre_affaires": total,
        "marge": margin,
        "panier_moyen": total / len(sales),
        "meilleurs_clients": sorted(by_client.items(), key=lambda x: x[1], reverse=True)[:5],
        "dettes_a_surveiller": sorted(debt_by_client.items(), key=lambda x: x[1], reverse=True)[:5],
        "meilleurs_produits": sorted(by_product.items(), key=lambda x: x[1], reverse=True),
        "prevision_mois_suivant": forecast,
    }


def main() -> None:
    result = summarize(generate_sales())
    print("Analyse des ventes en gros (données synthétiques)")
    print(f"Chiffre d'affaires : {result['chiffre_affaires']:,.0f} MAD")
    print(f"Marge estimée      : {result['marge']:,.0f} MAD")
    print(f"Panier moyen       : {result['panier_moyen']:,.0f} MAD")
    print(f"Prévision mois +1  : {result['prevision_mois_suivant']:,.0f} MAD")
    print("\nMeilleurs clients :")
    for name, amount in result["meilleurs_clients"]:  # type: ignore[union-attr]
        print(f"- {name}: {amount:,.0f} MAD")
    print("\nDettes à surveiller :")
    for name, amount in result["dettes_a_surveiller"]:  # type: ignore[union-attr]
        print(f"- {name}: {amount:,.0f} MAD")
    print("\nProduits :")
    for name, amount in result["meilleurs_produits"]:  # type: ignore[union-attr]
        print(f"- {name}: {amount:,.0f} MAD")


if __name__ == "__main__":
    main()
