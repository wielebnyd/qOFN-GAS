# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Documentation
- Related work: Step Ordered Fuzzy Numbers (SOFN), which share the number space of qOFN, and the
  formal theory of qOFN; Theorem 4 is now machine-checked in Rocq
- Theorem 1: the general "no uncertainty swelling" claim is narrowed to exact subtraction, in line
  with the formal theory of qOFN
- Version DOIs and a BibTeX entry

## [2.0.0] - 2026-12-20

Corrects version 1.0.0, whose results and claims should not be cited.

### Withdrawn
- Theorem 3 threshold `m_max > b_c - log2(delta_min)`; replaced by a bound on the truncation error
- Theorem 4 strict dominance ("proper superset"); replaced by a grid guarantee for a common factor
- Theorem 5 claim of NISQ resilience; replaced by a noise threshold for two given circuits
- Risk reduction 72.4% -> 9.6% as evidence for K=4: with equal total penalty K=2 decides the same
- Priority claims ("first"), which were not backed by a literature review

### Fixed
- Cost register overflow: widths now follow from the data (11 bits instead of 9 for K=4; 24 qubits)
- AQFT truncation of controlled constants dropped whole rotations instead of small bit components
- Uncomputation is the exact inverse of the computation, also with truncated AQFT
- Flag test encoded -6 instead of 5; it now covers all 4-bit values

### Changed
- `AQFT_M_MAX` defaults to `None` (exact QFT); the oracle reports an operator-norm error bound
- GAS takes one measurement per run and counts oracle queries (was: 256 shots over 16 states)
- `run_quantum_gas` takes a `CostModel` and returns `GasResult` (breaking)
- Theorem 3 check measures the sign-error probability instead of the most likely outcome
- Theorem 5 check reports the noise threshold, including when there is no transition

### Added
- Main example: portfolio driven by one interest rate (`rate_portfolio_benchmark.py`) with a map of
  conditions where K=4 beats or loses to Grover with one weight per item
- Baselines: crisp GAS in the same oracle, K=2 with matched penalties, mean and worst-case weights
- Query-count comparison with random search; `slow` pytest marker for the 24-qubit test

### Documentation
- READMEs, proofs, results, notebook and citation metadata rewritten to match the code
- Corrected references (Gilliam et al. 2021, Nam et al. 2018, Kosinski et al. 2003) and repository links

## [0.1.0] - 2026-12-13

Released on GitHub and Zenodo as v1.0.0. Entries below are kept as published; see 2.0.0 for
corrections.

### Added
- Initial implementation of qOFN-GAS algorithm
- 5 formal mathematical theorems with proofs
- Theorem verification script (`verify_qofn_theorems.py`)
- Knapsack benchmark experiment (`knapsack_qofn_benchmark.py`)
- Bilingual documentation (English/Polish)
- MIT License

### Added
- **Theorem 1**: Exact ring homomorphism from continuous OFN to stepwise qOFN (error 0.00e+00)
- **Theorem 2**: Clean ancilla oracle with K-independent qubit count via register recycling
- **Theorem 3**: AQFT truncation bound `m_max > b_c - log₂ δ_min` preserving quadratic speedup
- **Theorem 4**: Constructive proof of decision advantage for K≥3 over K=2/classical on nonlinear risk
- **Theorem 5**: Analytical decoherence threshold `ε_crit(K)` proving adaptive sharpening helps on NISQ

### Experimental Validation
- Knapsack instance: 4 items, W=12, K=4 α-levels
- Risk reduction: 72.4% (Classical/vOFN K=2) → 9.6% (qOFN K=4)
- 22-qubit circuit, AQFT m_max=5, ~80s simulation time
- Noise resilience: K=2 outperforms K=4 for all ε > 0 (p_2q ∈ {0.01, 0.03, 0.05})

### Documentation
- README.md with badges, research hypotheses, positioning tables
- docs/en/README.md, docs/pl/README.md (full bilingual docs)
- docs/en/experiment-results.md, docs/pl/experiment-results.md
- Formal proofs in `qofn_gas/formalne_dowody_matematyczne_qofn_gas.md`
- Technical documentation in docs/en/README.md and docs/pl/README.md
- **Proper citation of vOFN baseline**: Zarzycki, Żak, Czerniak 2025 (DOI:10.3390/app15137427)

### Infrastructure
- pyproject.toml with modern packaging (setuptools, pytest, black, ruff, mypy)
- MIT License
- CODE_OF_CONDUCT.md, CONTRIBUTING.md, SECURITY.md
- .gitignore for Python/Qiskit projects
- CITATION.cff for software citation
