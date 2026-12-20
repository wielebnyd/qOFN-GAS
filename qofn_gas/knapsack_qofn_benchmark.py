"""Eksperyment plecakowy qOFN-GAS.

Wyrocznia realizuje O = C^dagger * CNOT(znak) * C. Szerokości rejestrów są wyliczane z danych
(warunek braku przepełnienia z Twierdzenia 2), a C^dagger jest dokładną odwrotnością C także przy
obciętej AQFT.
"""

from __future__ import annotations

import math
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator

# ==============================================================================
# 1. DEFINICJA INSTANCJI PROBLEMU PLECAKOWEGO (N = 4, W = 12, SCALE = 2)
# ==============================================================================
# Instancja z nieliniowym wybrzuszeniem ryzyka na poziomach pośrednich alpha (k=1,2),
# rozdzielająca klasyczny GAS, liniowy vOFN (K=2) oraz schodkowy qOFN (K=4).
SCALE = 2
ALPHA_LEVELS = [0.25, 0.50, 0.75, 1.00]
CAPACITY_W = 12 * SCALE  # 24

items_knapsack: list[dict[str, Any]] = [
    {
        "name": "P0 (Ukryte wybrzuszenie na k=1,2; krańce płaskie)",
        "value": 15,
        "nominal_w": 6,
        "qofn_w": {"f": [12, 12, 12, 12], "g": [12, 18, 19, 12]},
    },
    {
        "name": "P1 (Lekko wyższy kraniec k=0, szybki spadek na k=1,2)",
        "value": 15,
        "nominal_w": 6,
        "qofn_w": {"f": [14, 12, 12, 12], "g": [11, 12, 12, 12]},
    },
    {
        "name": "P2 (Stabilny lekki partner)",
        "value": 11,
        "nominal_w": 5,
        "qofn_w": {"f": [10, 10, 10, 10], "g": [11, 10, 10, 10]},
    },
    {
        "name": "P3 (Ciężki element tła)",
        "value": 16,
        "nominal_w": 8,
        "qofn_w": {"f": [16, 16, 16, 16], "g": [18, 17, 16, 16]},
    },
]

N_ITEMS = len(items_knapsack)

QOFN_LEVELS, QOFN_PENALTIES = [0, 1, 2, 3], [2, 4, 4, 4]
VOFN_LEVELS, VOFN_PENALTIES = [0, 3], [2, 4]
# Ta sama suma kar co w qOFN (14), żeby K=2 i K=4 różniły się tylko liczbą poziomów.
VOFN_PENALTIES_MATCHED = [5, 9]

AQFT_M_MAX: int | None = None  # None = dokładna QFT; liczba = obcięcie rotacji rzędu m > m_max


# ==============================================================================
# 2. FUNKCJA KOSZTU I SZEROKOŚCI REJESTRÓW
# ==============================================================================
@dataclass(frozen=True)
class CostModel:
    """Całkowitoliczbowa funkcja kosztu: zysk, człon kierunkowy i kary za nadwyżkę wagi."""

    items: Sequence[dict[str, Any]]
    levels: Sequence[int]
    penalties: Sequence[int]
    capacity: int = CAPACITY_W
    scale: int = SCALE
    lambda_dir: int = 1
    branches: tuple[str, ...] = ("f", "g")

    def __post_init__(self) -> None:
        if len(self.levels) != len(self.penalties):
            raise ValueError("Liczba kar musi być równa liczbie aktywnych poziomów.")

    @property
    def n_items(self) -> int:
        return len(self.items)

    def linear_term(self, i: int) -> int:
        q = self.items[i]["qofn_w"]
        dir_sum = sum(q["g"][k] - q["f"][k] for k in self.levels)
        dir_term = int(round(dir_sum * (2.0 / len(self.levels))))
        return -self.scale * int(self.items[i]["value"]) + self.lambda_dir * dir_term

    def excess(self, bits: Sequence[int], branch: str, k: int) -> int:
        weight = sum(b * item["qofn_w"][branch][k] for b, item in zip(bits, self.items))
        return int(weight) - self.capacity

    def cost(self, bits: Sequence[int]) -> int:
        total = sum(b * self.linear_term(i) for i, b in enumerate(bits))
        for branch in self.branches:
            for k, p_k in zip(self.levels, self.penalties):
                total += p_k * max(0, self.excess(bits, branch, k))
        return total

    def all_costs(self) -> np.ndarray:
        """Koszty wszystkich 2^n zestawów; indeks = liczba, której bit i to x_i."""
        n = self.n_items
        return np.array([self.cost(index_to_bits(m, n)) for m in range(2**n)])

    def register_widths(self) -> tuple[int, int]:
        """Najmniejsze (b_w, b_c) bez przepełnienia U2 dla każdego x i osiągalnego y_best."""
        n = self.n_items
        excesses = [
            self.excess(index_to_bits(m, n), branch, k)
            for m in range(2**n)
            for branch in self.branches
            for k in self.levels
        ]
        costs = self.all_costs()
        # y_best startuje od 0 i przyjmuje tylko koszty ujemne.
        y_lo = min(0, int(costs.min()))
        return (
            signed_width(min(excesses), max(excesses)),
            signed_width(int(costs.min()), int(costs.max()) - y_lo),
        )


def index_to_bits(index: int, n: int) -> list[int]:
    return [(index >> i) & 1 for i in range(n)]


def signed_width(lo: int, hi: int) -> int:
    """Najmniejsza liczba bitów U2 mieszcząca cały przedział [lo, hi]."""
    bits = 1
    while lo < -(2 ** (bits - 1)) or hi > 2 ** (bits - 1) - 1:
        bits += 1
    return bits


def eval_cost_exact(
    bits: Sequence[int],
    active_levels: Sequence[int],
    penalty_weights: Sequence[int],
    lambda_dir: int = 1,
) -> int:
    """Koszt zestawu w instancji `items_knapsack`."""
    return CostModel(items_knapsack, active_levels, penalty_weights, lambda_dir=lambda_dir).cost(
        bits
    )


QOFN_MODEL = CostModel(items_knapsack, QOFN_LEVELS, QOFN_PENALTIES)
VOFN_MODEL = CostModel(items_knapsack, VOFN_LEVELS, VOFN_PENALTIES)
VOFN_MATCHED_MODEL = CostModel(items_knapsack, VOFN_LEVELS, VOFN_PENALTIES_MATCHED)
BITS_W, BITS_COST = QOFN_MODEL.register_widths()


def crisp_model() -> CostModel:
    """Ostry plecak w tej samej wyroczni: jedna gałąź i jeden poziom.

    Kara jest najmniejszą, przy której żaden zestaw ponad pojemność nie ma kosztu ujemnego.
    """
    items = [
        {**item, "qofn_w": {"f": [item["nominal_w"] * SCALE], "g": [item["nominal_w"] * SCALE]}}
        for item in items_knapsack
    ]
    unit = CostModel(items, [0], [1], branches=("f",))
    penalty = 1
    for m in range(2**N_ITEMS):
        bits = index_to_bits(m, N_ITEMS)
        excess = unit.excess(bits, "f", 0)
        if excess > 0:
            profit = SCALE * sum(b * int(item["value"]) for b, item in zip(bits, items_knapsack))
            penalty = max(penalty, math.ceil(profit / excess))
    return CostModel(items, [0], [penalty], branches=("f",))


# ==============================================================================
# 3. ARYTMETYKA AQFT
# ==============================================================================
def build_aqft(n_qubits: int, m_max: int | None, inverse: bool = False) -> QuantumCircuit:
    """AQFT bez rotacji kontrolowanych rzędu m > m_max (None = dokładna QFT)."""
    qc = QuantumCircuit(n_qubits, name=f"AQFT_{n_qubits}_m{m_max}")
    for j in reversed(range(n_qubits)):
        qc.h(j)
        for k in reversed(range(j)):
            m = j - k + 1
            if m_max is None or m <= m_max:
                qc.cp((2 * np.pi) / (2**m), k, j)
    for i in range(n_qubits // 2):
        qc.swap(i, n_qubits - 1 - i)
    return qc.inverse() if inverse else qc


def aqft_dropped_angle(n_qubits: int, m_max: int | None) -> float:
    """Suma kątów pominiętych w jednym przebiegu AQFT."""
    if m_max is None:
        return 0.0
    return sum((n_qubits - m + 1) * 2 * np.pi / 2**m for m in range(m_max + 1, n_qubits + 1))


def truncated_angle(value: int, power: int, m_max: int | None) -> float:
    """Kąt 2*pi*value/2^power bez składowych bitowych rzędu m > m_max.

    Bit s liczby |value| daje rotację rzędu m = power - s. Obcięcie usuwa więc tylko małe kąty,
    a nie całą rotację stałej. Składowe z m <= 0 są wielokrotnościami 2*pi.
    """
    magnitude, angle = abs(value), 0.0
    for s in range(magnitude.bit_length()):
        m = power - s
        if (magnitude >> s) & 1 and m >= 1 and (m_max is None or m <= m_max):
            angle += 2 * np.pi / 2**m
    return math.copysign(angle, value)


def aqft_add_constant(
    qc: QuantumCircuit,
    reg: QuantumRegister,
    value: int,
    controls: Sequence[Any] | None = None,
    m_max: int | None = None,
) -> float:
    """Dodaje stałą w bazie Fouriera i zwraca sumę pominiętych kątów.

    Fazy bez kontroli są jednokubitowe, więc nigdy nie są obcinane.
    """
    value = int(round(value))
    dropped = 0.0
    for j in range(len(reg)):
        power = len(reg) - j
        exact = truncated_angle(value, power, None)
        angle = truncated_angle(value, power, m_max) if controls else exact
        dropped += abs(exact - angle)
        if angle == 0.0:
            continue
        if not controls:
            qc.p(angle, reg[j])
        elif len(controls) == 1:
            qc.cp(angle, controls[0], reg[j])
        else:
            qc.mcp(angle, list(controls), reg[j])
    return dropped


def compute_strictly_positive_flag(
    qc: QuantumCircuit, w_reg: QuantumRegister, flag_qubit: Any
) -> None:
    """Odwraca `flag_qubit` wtedy i tylko wtedy, gdy liczba U2 w `w_reg` jest > 0."""
    qc.x(w_reg)
    qc.mcx(list(w_reg), flag_qubit)
    qc.x(w_reg)
    qc.x(w_reg[-1])
    qc.cx(w_reg[-1], flag_qubit)
    qc.x(w_reg[-1])


# ==============================================================================
# 4. WYROCZNIA
# ==============================================================================
def build_qofn_gas_oracle(
    model: CostModel, y_best: int, m_max: int | None = AQFT_M_MAX
) -> QuantumCircuit:
    """Wyrocznia fazowa (-1)^[C(x) < y_best]; kolejność rejestrów: x, w, cost, ovf, anc.

    `metadata["error_bound"]` ogranicza normę operatorową różnicy względem wyroczni dokładnej:
    każda pominięta rotacja kontrolowana o kącie phi wnosi co najwyżej |phi|, a C występuje
    dwa razy.
    """
    b_w, b_c = model.register_widths()
    lo, hi = -(2 ** (b_c - 1)), 2 ** (b_c - 1) - 1
    costs = model.all_costs()
    if costs.min() - y_best < lo or costs.max() - y_best > hi:
        raise ValueError(f"y_best={y_best} powoduje przepełnienie {b_c}-bitowego rejestru kosztu.")

    x_reg = QuantumRegister(model.n_items, "x")
    w_reg = QuantumRegister(b_w, "w")
    cost_reg = QuantumRegister(b_c, "cost")
    ovf = QuantumRegister(1, "ovf")
    anc = QuantumRegister(1, "anc")

    compute = QuantumCircuit(x_reg, w_reg, cost_reg, ovf, name="C")
    dropped = 2 * aqft_dropped_angle(b_c, m_max)

    # Rejestr kosztu pozostaje w bazie Fouriera przez całą akumulację.
    compute.compose(build_aqft(b_c, m_max), cost_reg, inplace=True)
    for i in range(model.n_items):
        dropped += aqft_add_constant(compute, cost_reg, model.linear_term(i), [x_reg[i]], m_max)
    aqft_add_constant(compute, cost_reg, -y_best)

    for branch in model.branches:
        for k, p_k in zip(model.levels, model.penalties):
            if p_k == 0:
                continue
            load = QuantumCircuit(x_reg, w_reg, ovf, name="V")
            load_dropped = 2 * aqft_dropped_angle(b_w, m_max)
            load.compose(build_aqft(b_w, m_max), w_reg, inplace=True)
            for i, item in enumerate(model.items):
                load_dropped += aqft_add_constant(
                    load, w_reg, item["qofn_w"][branch][k], [x_reg[i]], m_max
                )
            aqft_add_constant(load, w_reg, -model.capacity)
            load.compose(build_aqft(b_w, m_max, inverse=True), w_reg, inplace=True)
            compute_strictly_positive_flag(load, w_reg, ovf[0])

            load_qubits = [*x_reg, *w_reg, *ovf]
            compute.compose(load, load_qubits, inplace=True)
            for s in range(b_w - 1):  # flaga gwarantuje w > 0, więc bit znaku jest zerem
                dropped += aqft_add_constant(
                    compute, cost_reg, p_k * 2**s, [ovf[0], w_reg[s]], m_max
                )
            compute.compose(load.inverse(), load_qubits, inplace=True)
            dropped += 2 * load_dropped
    compute.compose(build_aqft(b_c, m_max, inverse=True), cost_reg, inplace=True)

    oracle = QuantumCircuit(x_reg, w_reg, cost_reg, ovf, anc, name="qOFN_GAS_Oracle")
    compute_qubits = oracle.qubits[:-1]
    oracle.compose(compute, compute_qubits, inplace=True)
    oracle.cx(cost_reg[-1], anc[0])
    oracle.compose(compute.inverse(), compute_qubits, inplace=True)
    oracle.metadata = {"error_bound": 2 * dropped}
    return oracle


def build_diffuser(n_qubits: int) -> QuantumCircuit:
    """Dyfuzja Grovera (z dokładnością do fazy globalnej)."""
    qc = QuantumCircuit(n_qubits, name="Diffuser")
    qc.h(range(n_qubits))
    qc.x(range(n_qubits))
    qc.h(n_qubits - 1)
    qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    qc.x(range(n_qubits))
    qc.h(range(n_qubits))
    return qc


@dataclass(frozen=True)
class OracleReport:
    """Działanie wyroczni na superpozycji wszystkich x, odczytane z symulacji obwodu."""

    marked: np.ndarray  # które x dostały fazę -1
    expected: np.ndarray  # które x spełniają C(x) < y_best
    clean_probability: float  # prawdopodobieństwo powrotu rejestrów pomocniczych do |0>
    success_probability: float  # P(C(x) < y_best) po jednej iteracji Grovera
    error_bound: float

    @property
    def wrong_signs(self) -> int:
        return int(np.sum(self.marked != self.expected))

    @property
    def is_exact(self) -> bool:
        return self.wrong_signs == 0 and abs(self.clean_probability - 1.0) < 1e-6


def simulate_oracle(
    model: CostModel,
    y_best: int,
    m_max: int | None = AQFT_M_MAX,
    simulator: AerSimulator | None = None,
) -> OracleReport:
    """Symuluje pełny obwód wyroczni i porównuje go z klasycznie policzonym predykatem."""
    simulator = simulator or AerSimulator(method="statevector")
    n = model.n_items
    oracle = build_qofn_gas_oracle(model, y_best, m_max)
    qc = QuantumCircuit(oracle.num_qubits)
    anc = oracle.num_qubits - 1
    qc.h(range(n))
    qc.x(anc)
    qc.h(anc)
    qc.compose(oracle, inplace=True)
    qc.h(anc)
    qc.x(anc)
    compiled = transpile(qc, simulator, optimization_level=1)
    compiled.save_statevector()
    state = np.asarray(simulator.run(compiled).result().get_statevector()).reshape(-1, 2**n)

    # Wiersz 0: wszystkie rejestry pomocnicze wróciły do stanu początkowego.
    amplitudes = state[0]
    expected = model.all_costs() < y_best
    # Faza globalna jest nieobserwowalna: wybieramy odniesienie zgodne z predykatem.
    reference = np.sum(amplitudes * np.where(expected, -1.0, 1.0))
    reference = reference / abs(reference) if abs(reference) > 1e-12 else 1.0
    marked = (amplitudes / reference).real < 0
    diffused = 2 * state.mean(axis=1, keepdims=True) - state
    probabilities = np.sum(np.abs(diffused) ** 2, axis=0)
    return OracleReport(
        marked=marked,
        expected=expected,
        clean_probability=float(np.sum(np.abs(amplitudes) ** 2)),
        success_probability=float(probabilities[expected].sum()),
        error_bound=float(oracle.metadata["error_bound"]),
    )


def grover_success_probability(n_marked: int, n_states: int, iterations: int) -> float:
    """Idealne P_succ po danej liczbie iteracji."""
    theta = math.asin(math.sqrt(n_marked / n_states))
    return math.sin((2 * iterations + 1) * theta) ** 2


def iteration_resources(model: CostModel, m_max: int | None = AQFT_M_MAX) -> dict[str, int]:
    """Zasoby jednej iteracji (wyrocznia + dyfuzja) po kompilacji do {rz, sx, x, cx}."""
    qc = build_qofn_gas_oracle(model, int(model.all_costs().min()), m_max)
    qc.compose(build_diffuser(model.n_items), range(model.n_items), inplace=True)
    compiled = transpile(qc, basis_gates=["rz", "sx", "x", "cx"], optimization_level=2)
    return {
        "qubits": qc.num_qubits,
        "cx": int(compiled.count_ops().get("cx", 0)),
        "depth": int(compiled.depth()),
    }


# ==============================================================================
# 5. GAS (JEDEN POMIAR NA URUCHOMIENIE) I PUNKTY ODNIESIENIA
# ==============================================================================
@dataclass(frozen=True)
class GasResult:
    best_index: int
    best_cost: int
    oracle_queries: int
    measurements: int
    queries_to_best: int  # zapytania do wyroczni do chwili znalezienia zwróconego stanu
    thresholds: tuple[int, ...]  # kolejne wartości y_best użyte w wyroczni


def grover_adaptive_search(
    costs: np.ndarray,
    rng: np.random.Generator,
    marked_fn: Callable[[int], np.ndarray] | None = None,
    query_budget: int | None = None,
) -> GasResult:
    """GAS z losową liczbą iteracji r < m i wzrostem m o 8/7 po nieudanej próbie.

    Każde uruchomienie kończy się jednym pomiarem, więc wynik zależy od wzmocnienia amplitudy,
    a nie od przeglądu wielu próbek. `marked_fn(y)` zwraca stany oznaczone przez wyrocznię;
    domyślnie jest to predykat costs < y. Rozkład pomiaru wynika z ewolucji w rejestrze x, co
    jest równoważne pełnemu obwodowi, gdy wyrocznia jest dokładna (`OracleReport.is_exact`).
    """
    n_states = len(costs)
    budget = query_budget if query_budget is not None else math.ceil(9 * math.sqrt(n_states))
    best, y_best = 0, int(costs[0])
    m, queries, measurements, queries_to_best = 1.0, 0, 0, 0
    thresholds = [y_best]
    marked = marked_fn(y_best) if marked_fn else costs < y_best
    while queries < budget:
        r = min(int(rng.integers(0, math.ceil(m))), budget - queries)
        amplitudes = np.full(n_states, 1 / math.sqrt(n_states))
        for _ in range(r):
            amplitudes = np.where(marked, -amplitudes, amplitudes)
            amplitudes = 2 * amplitudes.mean() - amplitudes
        probabilities = amplitudes**2
        candidate = int(rng.choice(n_states, p=probabilities / probabilities.sum()))
        # Pomiar bez iteracji też zużywa budżet, inaczej pętla mogłaby się nie skończyć.
        queries += max(r, 1)
        measurements += 1
        if costs[candidate] < y_best:
            best, y_best = candidate, int(costs[candidate])
            queries_to_best, m = queries, 1.0
            thresholds.append(y_best)
            marked = marked_fn(y_best) if marked_fn else costs < y_best
        else:
            m = min(m * 8 / 7, math.sqrt(n_states))
    return GasResult(best, y_best, queries, measurements, queries_to_best, tuple(thresholds))


def run_quantum_gas(
    model: CostModel,
    seed: int = 42,
    m_max: int | None = AQFT_M_MAX,
    simulator: AerSimulator | None = None,
) -> GasResult:
    """GAS, w którym oznaczenia stanów pochodzą z symulacji pełnego obwodu wyroczni."""

    def marked_by_circuit(y_best: int) -> np.ndarray:
        report = simulate_oracle(model, y_best, m_max, simulator)
        if not report.is_exact:
            raise RuntimeError(
                f"Wyrocznia niedokładna dla y_best={y_best}: złe znaki {report.wrong_signs}, "
                f"czystość {report.clean_probability:.4f}"
            )
        return report.marked

    return grover_adaptive_search(model.all_costs(), np.random.default_rng(seed), marked_by_circuit)


def random_search_queries(costs: np.ndarray, rng: np.random.Generator) -> int:
    """Liczba ocen kosztu do trafienia optimum przy losowaniu bez zwracania."""
    order = rng.permutation(len(costs))
    return int(np.argmax(costs[order] == costs.min())) + 1


def compare_query_counts(
    qubit_counts: Sequence[int], trials: int = 300, seed: int = 0
) -> list[dict[str, float]]:
    """Średnia liczba zapytań do znalezienia optimum na losowych kosztach: GAS kontra losowanie."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in qubit_counts:
        gas, rand, hits = [], [], 0
        for _ in range(trials):
            costs = rng.permutation(2**n)
            result = grover_adaptive_search(costs, rng)
            if result.best_cost == costs.min():
                hits += 1
                gas.append(result.queries_to_best)
            rand.append(random_search_queries(costs, rng))
        rows.append(
            {
                "n": n,
                "gas": float(np.mean(gas)) if gas else math.nan,
                "random": float(np.mean(rand)),
                "gas_success": hits / trials,
            }
        )
    return rows


def classical_knapsack(weights: Sequence[float], capacity: float) -> int:
    """Dokładny plecak przez przegląd zupełny; przy równym zysku wygrywa mniejsza waga."""

    def key(index: int) -> tuple[float, float]:
        bits = index_to_bits(index, len(weights))
        weight = sum(b * w for b, w in zip(bits, weights))
        value = sum(b * item["value"] for b, item in zip(bits, items_knapsack))
        return (value, -weight) if weight <= capacity else (-1.0, -weight)

    return max(range(2 ** len(weights)), key=key)


def item_weights(kind: str) -> list[float]:
    """Wagi zastępcze przedmiotów: `nominal`, `mean` (średnia z f i g) albo `worst` (maksimum)."""
    if kind == "nominal":
        return [float(item["nominal_w"]) for item in items_knapsack]
    reducer = {"mean": np.mean, "worst": np.max}[kind]
    return [
        float(reducer(item["qofn_w"]["f"] + item["qofn_w"]["g"])) / SCALE for item in items_knapsack
    ]


# ==============================================================================
# 6. OCENA RYZYKA W MODELU (TE SAME PROFILE CO W FUNKCJI KOSZTU)
# ==============================================================================
def monte_carlo_validation(bitstring: str, n_trials: int = 10000) -> dict[str, Any]:
    """Ryzyko przekroczenia pojemności przy losowaniu wag z profili qOFN.

    To ocena wewnątrz modelu, a nie niezależna walidacja: losowane są te same profile, które
    wchodzą do funkcji kosztu.
    """
    rng = np.random.default_rng(999)
    bits = [int(b) for b in reversed(bitstring)]
    profit = sum(bits[i] * items_knapsack[i]["value"] for i in range(N_ITEMS))
    violations = 0
    weights = []

    for _ in range(n_trials):
        total_w = 0.0
        for i in range(N_ITEMS):
            if bits[i] == 0:
                continue
            q = items_knapsack[i]["qofn_w"]
            alpha_sample = rng.uniform(0.0, 1.0)
            # Losowanie zbocza zgodnie z orientacją (g dla trendu rosnącego, f dla malejącego)
            is_pos_dir = sum(q["g"]) >= sum(q["f"])
            branch = q["g"] if (rng.uniform(0, 1) < (0.75 if is_pos_dir else 0.25)) else q["f"]
            w_val = np.interp(alpha_sample, ALPHA_LEVELS, [w / SCALE for w in branch])
            total_w += w_val
        weights.append(total_w)
        if total_w > 12.0:
            violations += 1

    return {
        "items": "+".join(f"P{i}" for i in range(N_ITEMS) if bits[i]) or "pusty",
        "profit": profit,
        "mean_w": np.mean(weights),
        "p95_w": np.percentile(weights, 95),
        "risk": violations / n_trials,
    }


def index_to_bitstring(index: int) -> str:
    return format(index, f"0{N_ITEMS}b")


def main() -> None:
    t0 = time.perf_counter()
    simulator = AerSimulator(method="statevector")
    quantum_rows = [
        ("GAS, wagi ostre", crisp_model()),
        ("GAS + vOFN (K=2), kary [2,4]", VOFN_MODEL),
        ("GAS + vOFN (K=2), kary [5,9]", VOFN_MATCHED_MODEL),
        ("GAS + qOFN (K=4)", QOFN_MODEL),
    ]
    print("=== EKSPERYMENT PLECAKOWY: WAGI OSTRE vs vOFN (K=2) vs qOFN (K=4) ===")
    header = (
        f"{'Metoda':<31} | {'Wybór':<6} | {'Zysk':>4} | {'Śr. waga':>8} | {'Ryzyko':>6} | "
        f"{'Optimum':>7} | {'Zapyt.':>6} | {'Kubity':>6} | {'CX/it':>6} | {'Głęb./it':>8}"
    )
    print(header)
    print("-" * len(header))
    for label, model in quantum_rows:
        result = run_quantum_gas(model, simulator=simulator)
        res = iteration_resources(model)
        mc = monte_carlo_validation(index_to_bitstring(result.best_index))
        is_optimal = "tak" if result.best_cost == model.all_costs().min() else "nie"
        print(
            f"{label:<31} | {mc['items']:<6} | {mc['profit']:4d} | {mc['mean_w']:8.2f} | "
            f"{mc['risk']:6.1%} | {is_optimal:>7} | {result.queries_to_best:6d} | "
            f"{res['qubits']:6d} | {res['cx']:6d} | {res['depth']:8d}"
        )
    for label, kind in [
        ("Klasycznie, waga nominalna", "nominal"),
        ("Klasycznie, waga średnia", "mean"),
        ("Klasycznie, najgorszy przypadek", "worst"),
    ]:
        mc = monte_carlo_validation(
            index_to_bitstring(classical_knapsack(item_weights(kind), CAPACITY_W / SCALE))
        )
        print(
            f"{label:<31} | {mc['items']:<6} | {mc['profit']:4d} | {mc['mean_w']:8.2f} | "
            f"{mc['risk']:6.1%} | {'tak':>7} | {'-':>6} | {'-':>6} | {'-':>6} | {'-':>8}"
        )

    print("\nZapytania do znalezienia optimum (losowe koszty, idealna wyrocznia):")
    for row in compare_query_counts([4, 6, 8, 10]):
        print(
            f"  N = 2^{row['n']:<2} | GAS {row['gas']:6.1f} (sukces {row['gas_success']:.0%}) | "
            f"losowanie bez zwracania {row['random']:6.1f}"
        )
    print(f"\nCzas: {time.perf_counter() - t0:.1f} s")


if __name__ == "__main__":
    main()
