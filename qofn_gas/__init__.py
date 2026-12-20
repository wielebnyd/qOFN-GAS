"""
qOFN-GAS: Quantum Grover Adaptive Search with Stepwise Ordered Fuzzy Numbers

A quantum combinatorial optimization algorithm extending Grover Adaptive Search
with stepwise Ordered Fuzzy Numbers (qOFN) based on Kosiński's OFN theory.

Key Features:
- Exact ring homomorphism from continuous OFN to stepwise qOFN (Theorem 1)
- Clean ancilla oracle with K-independent qubit count (Theorem 2)
- AQFT truncation bound preserving quadratic speedup (Theorem 3)
- Decision advantage for K≥3 over K=2/classical on nonlinear risk (Theorem 4)
- Adaptive sharpening for NISQ noise resilience (Theorem 5)
"""

__version__ = "0.1.0"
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