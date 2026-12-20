# Contributing to qOFN-GAS

Thank you for your interest in contributing! This project is pilot research (proof-of-concept) — contributions that help validate, extend, or improve the formalism are especially welcome.

## Ways to Contribute

### 1. Research Extensions (High Impact)
- **Larger problem instances**: Test on >8 items, >24 qubits
- **Real hardware**: IBM Quantum Runtime execution
- **Comparisons**: QAOA, tensor networks (MPS/PEPS), VQE
- **Complexity analysis**: Highly entangled states, scaling behavior

### 2. Code Improvements
- Performance optimization (circuit depth, CX count)
- Error mitigation (ZNE, CDR, PEC)
- Additional test cases for theorem verification
- Type hints, docstrings, test coverage

### 3. Documentation
- Tutorial notebooks for specific use cases
- Translation improvements (EN/PL)
- API reference generation

### 4. Formal Proofs
- Verification of proof steps
- Extension to additional theorems
- Coq/Lean formalization (ambitious!)

## Development Setup

```bash
# Clone and install in development mode
git clone https://github.com/wielebnyd/qOFN-GAS.git
cd qOFN-GAS
pip install -e .[dev,test]

# Run tests
pytest tests/ -v

# Run theorem verification
python qofn_gas/verify_qofn_theorems.py

# Run knapsack experiment
python qofn_gas/knapsack_qofn_benchmark.py

# Format code
black qofn_gas/ tests/
ruff check qofn_gas/ tests/
mypy qofn_gas/
```

## Pull Request Process

1. **Fork** the repository and create a feature branch
2. **Write tests** for new functionality
3. **Ensure all tests pass**: `pytest`, `black`, `ruff`, `mypy`
4. **Update documentation** if needed (README, docs/, docstrings)
5. **Submit PR** with clear description of changes and motivation

### PR Requirements
- All CI checks pass (tests, linting, type checking)
- No decrease in test coverage without justification
- Changes are backward compatible or include migration guide
- Mathematical changes include updated proofs in `docs/en/formal-proofs.md` and `docs/pl/formal-proofs.md`

## Code Style

- **Formatter**: Black (line length 100)
- **Linter**: Ruff (with standard rules + bug detection)
- **Type Checker**: MyPy (strict mode)
- **Imports**: Sorted by Ruff (isort compatible)

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add adaptive K selection based on noise calibration
fix: correct AQFT phase angle for controlled rotations
docs: update experiment results with new Monte Carlo runs
test: add test for Theorem 2 clean ancilla fidelity
refactor: extract oracle construction to separate module
```

## Reporting Issues

Use GitHub Issues with appropriate labels:
- `bug` — Something isn't working
- `enhancement` — New feature or improvement
- `research` — Theoretical question or extension
- `documentation` — Docs improvement
- `good first issue` — Suitable for newcomers

## Research Collaboration

If you're a researcher interested in collaboration:
- Open an issue with `research` label describing your idea
- We're particularly interested in: hardware execution, QAOA comparison, tensor network benchmarks, formal verification
- Co-authorship on publications is expected for substantial contributions

## License

By contributing, you agree that your contributions will be licensed under the MIT License (same as the project).
