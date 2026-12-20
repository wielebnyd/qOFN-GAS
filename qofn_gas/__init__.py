"""
qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

A quantum combinatorial optimization algorithm extending Grover Adaptive Search
with stepwise Ordered Fuzzy Numbers (qOFN) based on Kosiński's OFN theory.

Contents:
- exact sampling of OFN at K levels (Theorem 1)
- reversible oracle with clean work registers; qubit count grows as log K (Theorem 2)
- bound on the error of AQFT truncation (Theorem 3)
- grid guarantee under a common risk factor (Theorem 4) and the portfolio example
- noise threshold for circuits of different depth (Theorem 5)
"""

__version__ = "2.0.0"
__author__ = "Dawid Ewald"
__email__ = "dawid.ewald@pbs.edu.pl"
__license__ = "MIT"

# Main verification functions
from .verify_qofn_theorems import (
    verify_theorem_1_homomorphism,
    verify_theorem_2_clean_ancilla,
    verify_theorem_3_aqft_bound,
    verify_theorem_5_noise_sharpening,
    build_aqft,
    aqft_add_register,
)

# Knapsack benchmark
from .knapsack_qofn_benchmark import (
    main as run_knapsack_experiment,
    eval_cost_exact,
    items_knapsack,
    CAPACITY_W,
    SCALE,
    ALPHA_LEVELS,
    BITS_W,
    BITS_COST,
    AQFT_M_MAX,
)

# Main example: portfolio driven by one interest rate
from .rate_portfolio_benchmark import main as run_rate_portfolio_experiment

__all__ = [
    # Version info
    "__version__",
    "__author__",
    "__email__",
    "__license__",
    # Theorem verification
    "verify_theorem_1_homomorphism",
    "verify_theorem_2_clean_ancilla",
    "verify_theorem_3_aqft_bound",
    "verify_theorem_5_noise_sharpening",
    "build_aqft",
    "aqft_add_register",
    # Knapsack experiment
    "run_knapsack_experiment",
    "run_rate_portfolio_experiment",
    "eval_cost_exact",
    "items_knapsack",
    "CAPACITY_W",
    "SCALE",
    "ALPHA_LEVELS",
    "BITS_W",
    "BITS_COST",
    "AQFT_M_MAX",
]
