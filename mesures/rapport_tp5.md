# Rapport de mesures · TP5

Binôme : ……………… · Date : ……………… · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(…) | … unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…) | … unités |
| Liste triée + bisect | O(…) | … unités |
| Construction de l'arbre avec des prix déjà triés | O(…) | doubler n multiplie le temps par … |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | | | | |
| 10 000 | | | | |
| 100 000 | | | | |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.
2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?

## 2. Mesures

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0.1552 | 0.0083 | 0.0011 |
| 10 000 | 30 | 1.3426 | 0.0047 | 0.0014 |
| 100 000 | 39 | 18.0634 | 0.0157 | 0.0053 |

Arbre dégénéré (prix insérés dans l'ordre croissant) :
- `n = 1000` : hauteur `1000`, construction en `110.6 ms`
- `n = 2000` : hauteur `2000`, construction en `402.8 ms`
- `n = 4000` : hauteur `4000`, construction en `1615.6 ms`

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. **Comparaison prédictions et mesures :** Pour le filtre linéaire (`O(n)`), quand `n` passe de `1 000` à `100 000` (facteur `×100`), le temps passe de `0.1552 ms` à `18.0634 ms` (rapport d'environ `×116`), ce qui suit bien une croissance linéaire. Pour l'arbre binaire équilibré (`O(log n)`), la hauteur passe de `23` à `39` (`×1.7`) et le temps reste autour de quelques microsecondes (`0.0083 ms` à `0.0157 ms`, rapport d'environ `×1.9`), bien en dessous d'une croissance linéaire. Pour `bisect`, le temps de recherche reste très faible (`0.0011 ms` à `0.0053 ms`, rapport d'environ `×4.8`), et pour l'arbre dégénéré inséré dans l'ordre croissant (`O(n²)`), passer de `n = 1 000` à `n = 2 000` (`×2`) multiplie la durée par `402.8 / 110.6 ≈ 3.64`, puis de `2 000` à `4 000` (`×2`) par `1615.6 / 402.8 ≈ 4.01`, ce qui confirme le comportement quadratique.
2. **Écarts observés :** Les écarts proviennent des facteurs constants en Python, du cache processeur (localité mémoire d'une liste contiguë face aux pointeurs/nœuds dispersés de l'arbre), de l'activité du ramasse-miettes (`gc`) et du coût des comparaisons d'objets `Decimal` plutôt que des types primitifs.
3. **Recommandation pour SoukConnect :** Pour l'écran « produits entre 100 et 300 DH », une liste triée avec `bisect` (ou un ABR équilibré) est recommandée pour des requêtes fréquentes sur de grands catalogues, à condition que l'arbre ou la structure reste équilibré (ou que les mises à jour/tris ne soient pas plus coûteux que les lectures).