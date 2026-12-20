"""Główny przykład qOFN-GAS: portfel projektów zależny od jednej stopy procentowej.

Każdy projekt wymaga kapitału zależnego od zmiany stopy dr w [-3, +3] pp. Zmiana jest wspólna dla
całego portfela, a suma potrzebnego kapitału nie może przekroczyć budżetu. Poziom przynależności
alpha oznacza skalę zmiany, gałąź jej kierunek:

    |dr| = 4 * (1 - alpha) pp,  f: spadek stóp,  g: wzrost stóp.

Dodawanie OFN (ten sam poziom i ta sama gałąź) jest więc dodawaniem w tym samym scenariuszu.
Instancja jest ilustracyjna i została dobrana tak, żeby pokazać mechanizm; ogólniejszy obraz daje
`advantage_map`, która obejmuje też warunki niekorzystne dla qOFN.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import numpy as np

try:
    from qofn_gas.knapsack_qofn_benchmark import (
        CostModel,
        index_to_bits,
        iteration_resources,
        run_quantum_gas,
    )
except ModuleNotFoundError:  # uruchomienie pliku bezpośrednio, bez instalacji pakietu
    from knapsack_qofn_benchmark import (
        CostModel,
        index_to_bits,
        iteration_resources,
        run_quantum_gas,
    )

# ==============================================================================
# 1. INSTANCJA (mln zł; kolejność poziomów alpha = 0.25, 0.50, 0.75, 1.00)
# ==============================================================================
BUDGET = 13
MAX_SHIFT = 3.0  # pp
PROJECTS: list[dict[str, Any]] = [
    {
        "name": "A: deweloper, dług o zmiennej stopie",
        "value": 12,
        "qofn_w": {"f": [4, 5, 6, 7], "g": [10, 9, 8, 7]},
    },
    {
        "name": "B: portfel depozytowy, zyskuje na wzroście stóp",
        "value": 11,
        "qofn_w": {"f": [9, 8, 7, 6], "g": [3, 4, 5, 6]},
    },
    {
        "name": "C: leasing z zabezpieczeniem cap od +2 pp",
        "value": 14,
        "qofn_w": {"f": [5, 5, 6, 6], "g": [6, 10, 8, 6]},
    },
    {
        "name": "D: infrastruktura, stała stopa",
        "value": 10,
        "qofn_w": {"f": [6, 6, 6, 6], "g": [6, 6, 6, 6]},
    },
    {
        "name": "E: obligacje krótkoterminowe",
        "value": 6,
        "qofn_w": {"f": [4, 4, 4, 4], "g": [5, 4, 4, 4]},
    },
]
LABELS = [p["name"][0] for p in PROJECTS]


def capital_profile(project: dict[str, Any], shifts: np.ndarray) -> np.ndarray:
    """Kapitał przy zmianie stopy `shifts` (pp), liniowo między poziomami."""
    q = project["qofn_w"]
    nodes = np.arange(-3, 4)
    return np.interp(shifts, nodes, [*q["f"], *q["g"][2::-1]])


def portfolio_risk(bits: Sequence[int]) -> float:
    """P(kapitał > budżet) dla wspólnego dr o rozkładzie jednostajnym na [-3, 3] pp."""
    shifts = (np.arange(60000) + 0.5) / 60000 * 2 * MAX_SHIFT - MAX_SHIFT
    total = sum((b * capital_profile(p, shifts) for b, p in zip(bits, PROJECTS)), 0 * shifts)
    return float(np.mean(total > BUDGET + 1e-9))


# ==============================================================================
# 2. MODELE DECYZYJNE Z TĄ SAMĄ REGUŁĄ KARY
# ==============================================================================
def hard_constraint_model(
    items: Sequence[dict[str, Any]],
    levels: Sequence[int],
    capacity: int,
    branches: tuple[str, ...] = ("f", "g"),
) -> CostModel:
    """Najmniejsza wspólna kara, przy której minimum kosztu spełnia wszystkie ograniczenia modelu.

    Minimum jest wtedy zestawem o największym zysku spośród dopuszczalnych w danym modelu.
    """
    n = len(items)
    subsets = [index_to_bits(m, n) for m in range(2**n)]
    profits = np.array([sum(b * int(i["value"]) for b, i in zip(x, items)) for x in subsets])
    penalty = 0
    while True:
        penalty += 1
        model = CostModel(
            items, levels, [penalty] * len(levels), capacity, 1, lambda_dir=0, branches=branches
        )
        costs = model.all_costs()
        minima = np.flatnonzero(costs == costs.min())
        if np.all(costs[minima] == -profits[minima]):
            return model


def crisp_projects(weights: Sequence[int]) -> list[dict[str, Any]]:
    return [{**p, "qofn_w": {"f": [w], "g": [w]}} for p, w in zip(PROJECTS, weights)]


def decision_models() -> dict[str, CostModel]:
    """Ta sama wyrocznia i ta sama reguła kary; różni się tylko opis potrzebnego kapitału."""
    shifts = (np.arange(60000) + 0.5) / 60000 * 2 * MAX_SHIFT - MAX_SHIFT
    nominal = [int(p["qofn_w"]["f"][3]) for p in PROJECTS]
    # Wagi średnie są ułamkowe, więc liczymy je w ćwiartkach mln zł.
    mean = [int(round(4 * capital_profile(p, shifts).mean())) for p in PROJECTS]
    return {
        "Grover, wagi nominalne": hard_constraint_model(
            crisp_projects(nominal), [0], BUDGET, ("f",)
        ),
        "Grover, wagi średnie": hard_constraint_model(
            crisp_projects(mean), [0], 4 * BUDGET, ("f",)
        ),
        "qOFN-GAS, K=2": hard_constraint_model(PROJECTS, [0, 3], BUDGET),
        "qOFN-GAS, K=4": hard_constraint_model(PROJECTS, [0, 1, 2, 3], BUDGET),
    }


def selection_label(bits: Sequence[int]) -> str:
    return "+".join(name for b, name in zip(bits, LABELS) if b) or "brak"


def best_safe_profit_with_margin(weights: Sequence[float]) -> tuple[str, int]:
    """Najlepszy zysk bez ryzyka, jaki daje jedna waga na projekt przy dowolnym zapasie budżetu."""
    n = len(PROJECTS)
    values = np.array([p["value"] for p in PROJECTS])
    subsets = np.array([index_to_bits(m, n) for m in range(2**n)])
    totals, profits = subsets @ np.asarray(weights, dtype=float), subsets @ values
    best = ("brak", 0)
    for limit in np.unique(totals):
        allowed = totals <= limit + 1e-9
        top = profits[allowed].max()
        # Przy remisie przyjmujemy wariant korzystny dla metody porównawczej.
        for bits in subsets[allowed & (profits == top)]:
            if top > best[1] and portfolio_risk(bits) == 0.0:
                best = (selection_label(bits), int(top))
    return best


# ==============================================================================
# 3. GDZIE qOFN-GAS DZIAŁA LEPIEJ: LOSOWE PORTFELE
# ==============================================================================
GRID = np.linspace(-MAX_SHIFT, MAX_SHIFT, 61)
FAMILIES = {
    "tylko dług i stałe": ("floating", "stable"),
    "+ projekty równoważące": ("floating", "hedge", "stable"),
    "+ projekty z cap": ("floating", "hedge", "stable", "cap"),
}
METHODS = ("nominal", "mean", "K2", "K4", "scenarios")


def random_profile(kind: str, nominal: float, rng: np.random.Generator) -> np.ndarray:
    """Kapitał na siatce GRID. Próg zabezpieczenia cap jest ciągły, więc może minąć poziomy alpha."""
    slope = rng.uniform(0.05, 0.2) * nominal
    if kind == "stable":
        return np.full(len(GRID), nominal)
    if kind == "floating":
        return nominal + slope * GRID
    if kind == "hedge":
        return nominal - slope * GRID
    strike = rng.uniform(1.0, 2.5)
    rise = rng.uniform(0.2, 0.4) * nominal
    after = np.maximum(0.0, GRID - strike) / (MAX_SHIFT - strike)
    return nominal + np.where(
        GRID <= strike, rise * np.maximum(GRID, 0.0), rise * strike * (1 - after)
    )


def advantage_map(
    correlations: Sequence[float] = (0.0, 0.25, 0.5, 0.75, 1.0),
    target_risk: float = 0.05,
    n_items: int = 8,
    n_instances: int = 300,
    seed: int = 0,
) -> list[dict[str, Any]]:
    """Zysk każdej metody przy tym samym średnim ryzyku.

    `correlation` to prawdopodobieństwo, że projekt reaguje na wspólną zmianę stopy, a nie na własną.
    Każda metoda dostaje ten sam parametr strojenia: zapas budżetu. Minimum kosztu liczymy dokładnie
    i klasycznie, bo GAS szuka tego samego minimum, a porównujemy jakość modelu.
    """
    subsets = ((np.arange(2**n_items)[:, None] >> np.arange(n_items)) & 1).astype(float)
    margins = np.linspace(-0.3, 0.6, 61)
    levels = {"K2": [-3, 0, 3], "K4": [-3, -2, -1, 0, 1, 2, 3]}
    rows = []
    for family, kinds in FAMILIES.items():
        for rho in correlations:
            rng = np.random.default_rng(seed)  # te same portfele dla każdej korelacji
            test_rng = np.random.default_rng(seed + 1)
            risk = np.zeros((len(METHODS), len(margins), n_instances))
            profit = np.zeros_like(risk)
            for t in range(n_instances):
                nominal = rng.uniform(4, 9, n_items)
                values = rng.integers(8, 18, n_items).astype(float)
                chosen = rng.choice(kinds, n_items)
                profiles = np.array([random_profile(k, w, rng) for k, w in zip(chosen, nominal)])
                budget = 0.5 * nominal.sum()

                def draw(size: int, profiles: np.ndarray = profiles) -> np.ndarray:
                    own = test_rng.integers(0, len(GRID), (size, n_items))
                    common = test_rng.integers(0, len(GRID), (size, 1))
                    use_common = test_rng.uniform(size=(size, n_items)) < rho
                    return profiles[np.arange(n_items), np.where(use_common, common, own)]

                subset_risk = (draw(1500) @ subsets.T > budget + 1e-9).mean(axis=0)
                subset_profit = subsets @ values
                train = draw(200) @ subsets.T
                demand = {
                    "nominal": subsets @ nominal,
                    "mean": subsets @ profiles.mean(axis=1),
                    # 95. percentyl zapotrzebowania w 200 wylosowanych scenariuszach
                    "scenarios": np.quantile(train, 1 - target_risk, axis=0),
                }
                for name, shifts in levels.items():
                    nodes = np.searchsorted(GRID, np.array(shifts) - 1e-9)
                    demand[name] = (subsets @ profiles[:, nodes]).max(axis=1)
                for a, name in enumerate(METHODS):
                    allowed = demand[name][None, :] <= budget * (1 - margins[:, None]) + 1e-9
                    pick = np.where(allowed, subset_profit, -1.0).argmax(axis=1)
                    risk[a, :, t], profit[a, :, t] = subset_risk[pick], subset_profit[pick]

            def at_target(idx: np.ndarray, risk: Any = risk, profit: Any = profit) -> np.ndarray:
                out = []
                for a in range(len(METHODS)):
                    r, p = risk[a][:, idx].mean(axis=1), profit[a][:, idx].mean(axis=1)
                    order = np.lexsort((p, r))
                    # Najlepszy zysk osiągalny przy ryzyku nie większym niż r.
                    frontier = np.maximum.accumulate(p[order])
                    out.append(np.interp(target_risk, r[order], frontier, np.nan, np.nan))
                return np.array(out)

            point = at_target(np.arange(n_instances))
            boot_rng = np.random.default_rng(seed + 2)
            boot = np.array(
                [at_target(boot_rng.integers(0, n_instances, n_instances)) for _ in range(300)]
            )
            k4 = METHODS.index("K4")
            row: dict[str, Any] = {"family": family, "correlation": rho}
            for a, name in enumerate(METHODS):
                gain = 100 * (boot[:, k4] / boot[:, a] - 1)
                row[name] = float(point[a])
                row[f"gain_vs_{name}"] = float(100 * (point[k4] / point[a] - 1))
                row[f"ci_vs_{name}"] = tuple(np.nanpercentile(gain, [2.5, 97.5]).tolist())
            rows.append(row)
    return rows


# ==============================================================================
# 4. URUCHOMIENIE
# ==============================================================================
def main() -> None:
    print("=== PORTFEL ZALEŻNY OD JEDNEJ STOPY PROCENTOWEJ (budżet 13 mln zł) ===")
    header = (
        f"{'Metoda':<24} | {'Wybór':<5} | {'Zysk':>4} | {'Ryzyko':>6} | {'Optimum':>7} | "
        f"{'Zapyt.':>6} | {'Kubity':>6} | {'CX/it':>6}"
    )
    print(header)
    print("-" * len(header))
    for name, model in decision_models().items():
        result = run_quantum_gas(model)
        res = iteration_resources(model)
        bits = index_to_bits(result.best_index, len(PROJECTS))
        profit = sum(b * p["value"] for b, p in zip(bits, PROJECTS))
        optimal = "tak" if result.best_cost == model.all_costs().min() else "nie"
        print(
            f"{name:<24} | {selection_label(bits):<5} | {profit:4d} | {portfolio_risk(bits):6.1%} | "
            f"{optimal:>7} | {result.queries_to_best:6d} | {res['qubits']:6d} | {res['cx']:6d}"
        )

    shifts = (np.arange(60000) + 0.5) / 60000 * 2 * MAX_SHIFT - MAX_SHIFT
    print("\nNajlepszy zysk bez ryzyka przy dowolnie dobranym zapasie budżetu:")
    for name, weights in {
        "wagi nominalne": [p["qofn_w"]["f"][3] for p in PROJECTS],
        "wagi średnie": [capital_profile(p, shifts).mean() for p in PROJECTS],
        "wagi najgorsze": [max(p["qofn_w"]["f"] + p["qofn_w"]["g"]) for p in PROJECTS],
    }.items():
        label, profit = best_safe_profit_with_margin(weights)
        print(f"  {name:<15} {label:<4} zysk {profit}")

    print("\nLosowe portfele, ryzyko 5%: o ile % zysk K=4 przewyższa inne metody [95% CI]")
    for row in advantage_map():
        cells = " | ".join(
            f"{label} {row['gain_vs_' + m]:+5.1f} [{row['ci_vs_' + m][0]:+.1f}, "
            f"{row['ci_vs_' + m][1]:+.1f}]"
            for label, m in [
                ("nominalne", "nominal"),
                ("średnie", "mean"),
                ("K=2", "K2"),
                ("scenariusze", "scenarios"),
            ]
        )
        print(f"  {row['family']:<23} wspólność {row['correlation']:.2f} | {cells}")


if __name__ == "__main__":
    main()
