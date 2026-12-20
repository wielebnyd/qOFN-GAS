"""Tests for the main example: a portfolio driven by one interest rate."""

import numpy as np
import pytest

from qofn_gas.knapsack_qofn_benchmark import index_to_bits, simulate_oracle
from qofn_gas.rate_portfolio_benchmark import (
    BUDGET,
    PROJECTS,
    advantage_map,
    best_safe_profit_with_margin,
    capital_profile,
    decision_models,
    portfolio_risk,
    selection_label,
)

N = len(PROJECTS)
EXPECTED = {
    "Grover, wagi nominalne": ("A+C", 0.50),
    "Grover, wagi średnie": ("B+C", 11 / 30),
    "qOFN-GAS, K=2": ("C+D", 0.375),
    "qOFN-GAS, K=4": ("A+B", 0.0),
}


@pytest.mark.parametrize("name", EXPECTED)
def test_selection_and_risk(name):
    costs = decision_models()[name].all_costs()
    assert np.sum(costs == costs.min()) == 1  # no ties that could flip the story
    bits = index_to_bits(int(costs.argmin()), N)
    label, risk = EXPECTED[name]
    assert selection_label(bits) == label
    assert portfolio_risk(bits) == pytest.approx(risk, abs=1e-3)


def test_k4_optimum_is_best_risk_free_portfolio():
    """Independent check against the continuous risk, not against the cost function."""
    values = [p["value"] for p in PROJECTS]
    safe = [b for b in (index_to_bits(m, N) for m in range(2**N)) if portfolio_risk(b) == 0]
    assert selection_label(max(safe, key=lambda b: np.dot(b, values))) == "A+B"


def test_grid_feasibility_implies_zero_risk():
    """Profiles are linear between levels, so feasibility on the grid holds everywhere."""
    model = decision_models()["qOFN-GAS, K=4"]
    for m in range(2**N):
        bits = index_to_bits(m, N)
        feasible = all(model.excess(bits, b, k) <= 0 for b in "fg" for k in model.levels)
        assert feasible == (portfolio_risk(bits) == 0.0)


def test_level_order_matches_rate_shift():
    cap = PROJECTS[2]
    assert capital_profile(cap, np.array([2.0]))[0] == 10  # peak at +2 pp
    assert capital_profile(cap, np.array([-3.0, 0.0, 3.0])).tolist() == [5, 6, 6]


def test_margin_cannot_replace_the_profile():
    nominal = [p["qofn_w"]["f"][3] for p in PROJECTS]
    worst = [max(p["qofn_w"]["f"] + p["qofn_w"]["g"]) for p in PROJECTS]
    assert best_safe_profit_with_margin(nominal)[1] == 14
    assert best_safe_profit_with_margin(worst)[1] == 17
    assert BUDGET == 13


def test_advantage_map_shows_both_regimes():
    rows = {
        (r["family"], r["correlation"]): r
        for r in advantage_map(correlations=(0.0, 1.0), n_instances=150)
    }
    common, independent = rows[("+ projekty z cap", 1.0)], rows[("+ projekty z cap", 0.0)]
    assert common["ci_vs_mean"][0] > 0 and common["ci_vs_nominal"][0] > 0
    assert common["ci_vs_K2"][0] > 0
    assert independent["ci_vs_mean"][1] < 0
    # Monotone profiles: intermediate levels add nothing.
    assert rows[("tylko dług i stałe", 1.0)]["gain_vs_K2"] == pytest.approx(0.0, abs=1e-9)


@pytest.mark.slow
@pytest.mark.parametrize("name", EXPECTED)
def test_full_oracle(name):
    assert simulate_oracle(decision_models()[name], 0).is_exact


def test_grid_bound_for_lipschitz_profiles():
    """Theorem 4(a): excess between levels is at most L * gap / 2."""
    rng = np.random.default_rng(0)
    alpha = np.linspace(0.25, 1.0, 751)
    levels = np.linspace(0.25, 1.0, 4)
    for _ in range(200):
        profile = sum(a * np.sin(w * alpha + p) for a, w, p in rng.uniform(0, 6, (3, 3)))
        lipschitz = np.max(np.abs(np.diff(profile))) / (alpha[1] - alpha[0])
        limit = np.interp(levels, alpha, profile).max()
        assert profile.max() - limit <= lipschitz * 0.25 / 2 + 1e-9
