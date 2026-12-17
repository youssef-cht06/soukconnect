# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(…) |
| Préparer les commandes dans l'ordre d'arrivée | | | O(…) |
| Retrouver un produit par sa référence (SKU) | | | O(…) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(…) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.
## Mesures obtenues

| n | linéaire (ms) | index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1000 | 0.05843 | 0.00015 | 0.10370 | 0.05280 |
| 10000 | 0.63162 | 0.00015 | 6.50470 | 0.58140 |

## Interprétation

### 1. Quand `n` est multiplié par 10, par combien est multiplié chaque temps ? Est-ce conforme à vos prédictions ?
- **Recherche linéaire (`rechercher_lineaire`) :** passe de `0.05843 ms` à `0.63162 ms` (environ **×10.8**), ce qui correspond bien à une complexité linéaire en **`O(n)`**.
- **Recherche par index (`trouver`) :** reste à `0.00015 ms` (**×1**), conforme à un accès direct en **`O(1)`**.
- **Vider une liste avec `pop(0)` :** passe de `0.10370 ms` à `6.50470 ms` (environ **×62.7**, tendant vers une croissance quadratique **`O(n²)`** quand `n` augmente).
- **Vider une deque avec `popleft()` :** passe de `0.05280 ms` à `0.58140 ms` (environ **×11** sur cette plage de tailles), car `popleft()` lui-même est en **`O(1)`** et l'opération est répétée `n` fois (`1000` puis `10000` appels).
- Dans l'ensemble, les résultats sont conformes aux prédictions théoriques.

### 2. Pourquoi vider une liste avec `pop(0)` est-il si lent, alors qu'un seul `pop(0)` paraît instantané ?
- Un seul appel à `pop(0)` paraît très rapide à l'œil nu, mais en interne il supprime l'élément à l'indice `0` et **décale tous les éléments suivants d'une case vers la gauche** (`O(n)`).
- Quand on vide toute la liste en répétant `pop(0)` `n` fois, le nombre total de déplacements vaut environ `n + (n - 1) + ... + 1`, soit **`O(n²)`**, ce qui fait grimper le temps très vite dès que `n` grandit. À l'inverse, `deque.popleft()` retire directement en tête en **`O(1)`**.