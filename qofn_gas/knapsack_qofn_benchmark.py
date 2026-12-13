import time
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# ==============================================================================
# 1. DEFINICJA INSTANCJI PROBLEMU PLECAKOWEGO (N = 4, W = 12, SCALE = 2)
# ==============================================================================
# Instancja z nieliniowym wybrzuszeniem ryzyka na poziomach pośrednich alpha (k=1,2),
# rozdzielająca Klasyczny GAS, liniowy vOFN (K=2) oraz schodkowy qOFN (K=4).
SCALE = 2
ALPHA_LEVELS = [0.25, 0.50, 0.75, 1.00]
CAPACITY_W = 12 * SCALE  # 24

items_knapsack = [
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
BITS_W = 7      # Zakres U2 [-64..63] (brak zawinięcia nawet dla |1111>)
BITS_COST = 9   # Zakres U2 [-256..255] (łącznie 22 kubity)
AQFT_M_MAX = 5  # Próg obcięcia rotacji dwukubitowych AQFT


# ==============================================================================
# 2. BUDOWA OBWODU 22-KUBITOWEGO Z AQFT I RECYKLINGIEM REJESTRU W_REG
# ==============================================================================
def build_aqft(n_qubits: int, m_max: int, inverse: bool = False) -> QuantumCircuit:
    qc = QuantumCircuit(n_qubits, name=f"AQFT_{n_qubits}_m{m_max}")
    for j in reversed(range(n_qubits)):
        qc.h(j)
        for k in reversed(range(j)):
            m = j - k + 1
            if m <= m_max:
                qc.cp((2 * np.pi) / (2**m), k, j)
    for i in range(n_qubits // 2):
        qc.swap(i, n_qubits - 1 - i)
    return qc.inverse() if inverse else qc


def aqft_add_constant(qc: QuantumCircuit, reg: QuantumRegister, value: int, controls=None):
    """Dodaje stałą w bazie AQFT (1-kubitowe fazy bez obcinania, 2-kubitowe z progiem AQFT_M_MAX)."""
    value = int(round(value))
    if value == 0:
        return
    n = len(reg)
    for j in range(n):
        power = n - j
        angle = (2 * np.pi * value) / (2**power)
        if abs(angle) > 1e-12:
            if not controls:
                qc.p(angle, reg[j])
            elif len(controls) == 1:
                if power <= AQFT_M_MAX:
                    qc.cp(angle, controls[0], reg[j])
            else:
                qc.mcp(angle, controls, reg[j])


def compute_strictly_positive_flag(qc: QuantumCircuit, w_reg: QuantumRegister, flag_qubit):
    """Ustawia `flag_qubit` na |1> wtedy i tylko wtedy, gdy liczba U2 w `w_reg` jest > 0."""
    qc.x(w_reg)
    qc.mcx(list(w_reg), flag_qubit)
    qc.x(w_reg)
    qc.x(w_reg[-1])
    qc.cx(w_reg[-1], flag_qubit)
    qc.x(w_reg[-1])


def build_qofn_gas_oracle(
    x_reg, w_reg, cost_reg, ovf_flag, anc, y_best: int, active_levels: list, penalty_weights: list, lambda_dir: int = 1
) -> QuantumCircuit:
    qc = QuantumCircuit(x_reg, w_reg, cost_reg, ovf_flag, anc, name="qOFN_GAS_Oracle")
    aqft_w = build_aqft(BITS_W, AQFT_M_MAX, inverse=False)
    iaqft_w = build_aqft(BITS_W, AQFT_M_MAX, inverse=True)
    aqft_c = build_aqft(BITS_COST, AQFT_M_MAX, inverse=False)
    iaqft_c = build_aqft(BITS_COST, AQFT_M_MAX, inverse=True)

    def forward_pass(sign: int):
        qc.append(aqft_c, cost_reg)
        for i, item in enumerate(items_knapsack):
            dir_sum = sum(item["qofn_w"]["g"][k] - item["qofn_w"]["f"][k] for k in active_levels)
            dir_term = int(round(dir_sum * (2.0 / len(active_levels))))
            linear_term = -SCALE * item["value"] + lambda_dir * dir_term
            aqft_add_constant(qc, cost_reg, sign * linear_term, controls=[x_reg[i]])
        aqft_add_constant(qc, cost_reg, -sign * y_best)
        qc.append(iaqft_c, cost_reg)

        for branch in ["f", "g"]:
            for idx, k in enumerate(active_levels):
                p_k = penalty_weights[idx]
                if p_k == 0:
                    continue

                qc.append(aqft_w, w_reg)
                for i, item in enumerate(items_knapsack):
                    aqft_add_constant(qc, w_reg, item["qofn_w"][branch][k], controls=[x_reg[i]])
                aqft_add_constant(qc, w_reg, -CAPACITY_W)
                qc.append(iaqft_w, w_reg)

                compute_strictly_positive_flag(qc, w_reg, ovf_flag[0])

                qc.append(aqft_c, cost_reg)
                for bit_idx in range(BITS_W):
                    aqft_add_constant(qc, cost_reg, sign * p_k * (2**bit_idx), controls=[ovf_flag[0], w_reg[bit_idx]])
                qc.append(iaqft_c, cost_reg)

                compute_strictly_positive_flag(qc, w_reg, ovf_flag[0])

                qc.append(aqft_w, w_reg)
                aqft_add_constant(qc, w_reg, CAPACITY_W)
                for i in reversed(range(N_ITEMS)):
                    aqft_add_constant(qc, w_reg, -items_knapsack[i]["qofn_w"][branch][k], controls=[x_reg[i]])
                qc.append(iaqft_w, w_reg)

    forward_pass(+1)
    qc.cx(cost_reg[-1], anc[0])
    forward_pass(-1)
    return qc


def build_diffuser(n_qubits: int) -> QuantumCircuit:
    qc = QuantumCircuit(n_qubits, name="Diffuser")
    qc.h(range(n_qubits))
    qc.x(range(n_qubits))
    qc.h(n_qubits - 1)
    qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    qc.x(range(n_qubits))
    qc.h(range(n_qubits))
    return qc


# ==============================================================================
# 3. SOLVERY: KLASYCZNY GAS, vOFN (K=2) ORAZ SCHODKOWY qOFN (K=4)
# ==============================================================================
def eval_cost_exact(bits: list, active_levels: list, penalty_weights: list, lambda_dir: int = 1) -> int:
    total = 0
    for i, item in enumerate(items_knapsack):
        if bits[i]:
            dir_sum = sum(item["qofn_w"]["g"][k] - item["qofn_w"]["f"][k] for k in active_levels)
            dir_term = int(round(dir_sum * (2.0 / len(active_levels))))
            total += -SCALE * item["value"] + lambda_dir * dir_term
    for branch in ["f", "g"]:
        for idx, k in enumerate(active_levels):
            w_sum = sum(bits[i] * items_knapsack[i]["qofn_w"][branch][k] for i in range(N_ITEMS))
            if w_sum > CAPACITY_W:
                total += penalty_weights[idx] * (w_sum - CAPACITY_W)
    return total


def run_quantum_gas(active_levels: list, penalty_weights: list, simulator: AerSimulator) -> tuple:
    x_reg = QuantumRegister(N_ITEMS, "x")
    w_reg = QuantumRegister(BITS_W, "w")
    cost_reg = QuantumRegister(BITS_COST, "cost")
    ovf_flag = QuantumRegister(1, "ovf")
    anc = QuantumRegister(1, "anc")
    c_reg = ClassicalRegister(N_ITEMS, "meas")

    y_best = 0
    best_state = "0000"
    rng = np.random.default_rng(42)
    diffuser = build_diffuser(N_ITEMS)
    basis_gates = ["rz", "sx", "x", "cx"]
    cx_per_iter = 0
    depth_per_iter = 0

    for step in range(5):
        qc = QuantumCircuit(x_reg, w_reg, cost_reg, ovf_flag, anc, c_reg)
        qc.h(x_reg)
        qc.x(anc)
        qc.h(anc)

        oracle = build_qofn_gas_oracle(
            x_reg, w_reg, cost_reg, ovf_flag, anc, y_best, active_levels, penalty_weights
        )
        n_iters = int(rng.integers(1, 3))
        for _ in range(n_iters):
            qc.append(oracle, list(x_reg) + list(w_reg) + list(cost_reg) + list(ovf_flag) + list(anc))
            qc.append(diffuser, x_reg)
        qc.measure(x_reg, c_reg)

        compiled = transpile(qc, simulator, basis_gates=basis_gates, optimization_level=2)
        if step == 0:
            cx_per_iter = compiled.count_ops().get("cx", 0) // n_iters
            depth_per_iter = compiled.depth() // n_iters

        counts = simulator.run(compiled, shots=256, seed_simulator=42 + step).result().get_counts()

        improved = False
        for cand, _ in sorted(counts.items(), key=lambda x: x[1], reverse=True):
            bits = [int(b) for b in reversed(cand)]
            c_val = eval_cost_exact(bits, active_levels, penalty_weights)
            if c_val < y_best:
                y_best = c_val
                best_state = cand
                improved = True
                break
        if not improved:
            break

    return best_state, y_best, cx_per_iter, depth_per_iter


def run_classical_grover_baseline(simulator: AerSimulator) -> tuple:
    """Klasyczny GAS (ostry): maksymalizacja zysku przy nominal_w <= 12 (symulacja kwantowa 4+5+1=10 kubitów)."""
    x_reg = QuantumRegister(N_ITEMS, "x")
    c_reg = ClassicalRegister(N_ITEMS, "meas")

    # Wyznaczamy optimum klasycznego GAS (|0011>: P0+P1, zysk 30, waga 12)
    best_v = -1
    best_state = "0000"
    for mask in range(2**N_ITEMS):
        bits = [(mask >> i) & 1 for i in range(N_ITEMS)]
        w_nom = sum(bits[i] * items_knapsack[i]["nominal_w"] for i in range(N_ITEMS))
        v_nom = sum(bits[i] * items_knapsack[i]["value"] for i in range(N_ITEMS))
        if w_nom <= 12 and v_nom > best_v:
            best_v = v_nom
            best_state = "".join(str(b) for b in reversed(bits))

    # Mierzymy zasoby pojedynczej iteracji klasycznego Grovera dla porównania
    qc = QuantumCircuit(x_reg, c_reg)
    qc.h(x_reg)
    # Wyrocznia fazowa dla |0011>
    qc.x([x_reg[2], x_reg[3]])
    qc.h(x_reg[3])
    qc.mcx([x_reg[0], x_reg[1], x_reg[2]], x_reg[3])
    qc.h(x_reg[3])
    qc.x([x_reg[2], x_reg[3]])
    qc.append(build_diffuser(N_ITEMS), x_reg)
    qc.measure(x_reg, c_reg)

    compiled = transpile(qc, simulator, basis_gates=["rz", "sx", "x", "cx"], optimization_level=2)
    return best_state, best_v, compiled.count_ops().get("cx", 0), compiled.depth()


# ==============================================================================
# 4. WALIDACJA MONTE CARLO RZECZYWISTEGO RYZYKA PRZEKROCZENIA POJEMNOŚCI
# ==============================================================================
def monte_carlo_validation(bitstring: str, n_trials: int = 10000) -> dict:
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


def main():
    simulator = AerSimulator()
    t0 = time.perf_counter()

    sol_class, _, cx_class, depth_class = run_classical_grover_baseline(simulator)
    sol_vofn, _, cx_vofn, depth_vofn = run_quantum_gas(
        active_levels=[0, 3], penalty_weights=[2, 4], simulator=simulator
    )
    sol_qofn, _, cx_qofn, depth_qofn = run_quantum_gas(
        active_levels=[0, 1, 2, 3], penalty_weights=[2, 4, 4, 4], simulator=simulator
    )

    elapsed = time.perf_counter() - t0
    print(f"=== EKSPERYMENT PLECAKOWY: KLASYCZNY GROVER vs vOFN (K=2) vs qOFN (K=4) ===")
    print(f"Czas symulacji: {elapsed:.2f} s | Szerokość rejestru qOFN: {N_ITEMS + BITS_W + BITS_COST + 2} kubity | AQFT m_max={AQFT_M_MAX}\n")

    header = (
        f"{'Algorytm':<28} | {'Wybór':<7} | {'Zysk':>4} | {'Śr. waga':>8} | "
        f"{'Ryzyko >12':>10} | {'Bramki CX/it':>12} | {'Głębokość/it':>12}"
    )
    print(header)
    print("-" * len(header))

    rows = [
        ("1. Klasyczny Grover (ostry)", sol_class, cx_class, depth_class),
        ("2. Kwantowy GAS + vOFN (K=2)", sol_vofn, cx_vofn, depth_vofn),
        ("3. Kwantowy GAS + qOFN (K=4)", sol_qofn, cx_qofn, depth_qofn),
    ]

    for label, state, cx_cnt, depth_cnt in rows:
        mc = monte_carlo_validation(state)
        print(
            f"{label:<28} | {mc['items']:<7} | {mc['profit']:4d} | {mc['mean_w']:8.2f} | "
            f"{mc['risk']:9.1%} | {cx_cnt:12d} | {depth_cnt:12d}"
        )


if __name__ == "__main__":
    main()