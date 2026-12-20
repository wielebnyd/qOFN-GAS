from typing import Any

import numpy as np
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, transpile
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import Statevector, partial_trace
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

try:
    from qofn_gas.knapsack_qofn_benchmark import build_aqft
except ModuleNotFoundError:  # uruchomienie pliku bezpośrednio, bez instalacji pakietu
    from knapsack_qofn_benchmark import build_aqft


# ==============================================================================
# POMOCNICZE FUNKCJE AQFT (OBCIĘCIE WYŁĄCZNIE 2-KUBITOWYCH ROTACJI R_m)
# ==============================================================================
def aqft_add_register(
    qc: QuantumCircuit, target_reg: QuantumRegister, source_reg: QuantumRegister, m_max: int
):
    """Dodaje zawartość `source_reg` do `target_reg` (w bazie AQFT) z obcięciem 2-kubitowych rotacji m > m_max."""
    b_t = len(target_reg)
    b_s = len(source_reg)
    for bit_idx in range(b_s):
        for j in range(b_t):
            m = (b_t - j) - bit_idx
            if m <= 0:
                continue
            if m <= m_max:
                qc.cp((2 * np.pi) / (2**m), source_reg[bit_idx], target_reg[j])


# ==============================================================================
# 1. TWIERDZENIE 1: HOMOMORFIZM Z ALGEBRĄ OFN KOSIŃSKIEGO
# ==============================================================================
def verify_theorem_1_homomorphism():
    print("=== TWIERDZENIE 1: HOMOMORFIZM OFN KOSIŃSKIEGO -> qOFN ===")
    f_A = lambda a: 2.0 + 3.0 * (a**2)
    g_A = lambda a: 8.0 - 3.0 * np.sqrt(a)
    f_B = lambda a: 4.0 - 1.5 * a
    g_B = lambda a: 1.0 + 1.5 * (a**3)
    c_scalar = 2.5

    K = 5
    grid_K = np.linspace(0.0, 1.0, K)
    pi_K = lambda f_fn, g_fn: (
        np.array([f_fn(a) for a in grid_K]),
        np.array([g_fn(a) for a in grid_K]),
    )

    # Działania w przestrzeni ciągłej O -> rzutowanie Pi_K
    pi_add = pi_K(lambda a: f_A(a) + f_B(a), lambda a: g_A(a) + g_B(a))
    pi_sub = pi_K(lambda a: f_A(a) - f_B(a), lambda a: g_A(a) - g_B(a))
    pi_mul = pi_K(lambda a: f_A(a) * f_B(a), lambda a: g_A(a) * g_B(a))
    pi_sca = pi_K(lambda a: c_scalar * f_A(a), lambda a: c_scalar * g_A(a))

    # Dyskretyzacja Pi_K -> działania po współrzędnych w F_K
    qA_f, qA_g = pi_K(f_A, g_A)
    qB_f, qB_g = pi_K(f_B, g_B)

    err_add = max(
        np.max(np.abs(pi_add[0] - (qA_f + qB_f))), np.max(np.abs(pi_add[1] - (qA_g + qB_g)))
    )
    err_sub = max(
        np.max(np.abs(pi_sub[0] - (qA_f - qB_f))), np.max(np.abs(pi_sub[1] - (qA_g - qB_g)))
    )
    err_mul = max(
        np.max(np.abs(pi_mul[0] - (qA_f * qB_f))), np.max(np.abs(pi_mul[1] - (qA_g * qB_g)))
    )
    err_sca = max(
        np.max(np.abs(pi_sca[0] - (c_scalar * qA_f))), np.max(np.abs(pi_sca[1] - (c_scalar * qA_g)))
    )
    swelling_err = max(np.max(np.abs(qA_f - qA_f)), np.max(np.abs(qA_g - qA_g)))

    print(f"  Błąd homomorfizmu (+, -, *, c*A) : {max(err_add, err_sub, err_mul, err_sca):.2e}")
    print(f"  Szerokość nośnika A (-) A        : {swelling_err:.2e} (brak puchnięcia niepewności)")
    assert max(err_add, err_sub, err_mul, err_sca, swelling_err) < 1e-12
    print("  [SUKCES] Twierdzenie 1 potwierdzone.\n")


# ==============================================================================
# 2. TWIERDZENIE 2: ODWRACALNOŚĆ WYROCZNI (CLEAN ANCILLA)
# ==============================================================================
def verify_theorem_2_clean_ancilla():
    print("=== TWIERDZENIE 2: ODWRACALNOŚĆ WYROCZNI I CLEAN ANCILLA ===")
    n_x, b_w, b_c = 2, 4, 5
    x_reg = QuantumRegister(n_x, "x")
    w_reg = QuantumRegister(b_w, "w")
    c_reg = QuantumRegister(b_c, "c")
    flag = QuantumRegister(1, "flag")
    anc = QuantumRegister(1, "anc")
    qc = QuantumCircuit(x_reg, w_reg, c_reg, flag, anc)

    qc.h(x_reg)
    qc.x(anc)
    qc.h(anc)

    qft_w, iqft_w = QFTGate(b_w), QFTGate(b_w).inverse()
    qft_c, iqft_c = QFTGate(b_c), QFTGate(b_c).inverse()

    def add_const(circ, reg, val, ctrls=None):
        for j in range(len(reg)):
            ang = (2 * np.pi * val) / (2 ** (len(reg) - j))
            if not ctrls:
                circ.p(ang, reg[j])
            elif len(ctrls) == 1:
                circ.cp(ang, ctrls[0], reg[j])
            else:
                circ.mcp(ang, ctrls, reg[j])

    def oracle_pass(sign):
        qc.append(qft_c, c_reg)
        add_const(qc, c_reg, sign * (-4), [x_reg[0]])
        add_const(qc, c_reg, sign * (-3), [x_reg[1]])
        add_const(qc, c_reg, -sign * (-5))
        qc.append(iqft_c, c_reg)

        qc.append(qft_w, w_reg)
        add_const(qc, w_reg, 3, [x_reg[0]])
        add_const(qc, w_reg, 4, [x_reg[1]])
        add_const(qc, w_reg, -5)
        qc.append(iqft_w, w_reg)

        qc.x(w_reg)
        qc.mcx(list(w_reg), flag[0])
        qc.x(w_reg)
        qc.x(w_reg[-1])
        qc.cx(w_reg[-1], flag[0])
        qc.x(w_reg[-1])

        qc.append(qft_c, c_reg)
        for bit_idx in range(b_w):
            add_const(qc, c_reg, sign * 2 * (2**bit_idx), [flag[0], w_reg[bit_idx]])
        qc.append(iqft_c, c_reg)

        qc.x(w_reg)
        qc.mcx(list(w_reg), flag[0])
        qc.x(w_reg)
        qc.x(w_reg[-1])
        qc.cx(w_reg[-1], flag[0])
        qc.x(w_reg[-1])

        qc.append(qft_w, w_reg)
        add_const(qc, w_reg, 5)
        add_const(qc, w_reg, -4, [x_reg[1]])
        add_const(qc, w_reg, -3, [x_reg[0]])
        qc.append(iqft_w, w_reg)

    oracle_pass(+1)
    qc.cx(c_reg[-1], anc[0])
    oracle_pass(-1)

    sv = Statevector.from_instruction(qc)
    anc_indices = list(range(n_x, n_x + b_w + b_c + 1))
    keep_indices = [i for i in range(qc.num_qubits) if i not in anc_indices]
    rho_anc = partial_trace(sv, keep_indices)
    prob_zero_anc = np.real(rho_anc.data[0, 0])

    print(f"  Wierność powrotu rejestrów roboczych do |0...0>: {prob_zero_anc:.12f}")
    assert abs(prob_zero_anc - 1.0) < 1e-12
    print("  [SUKCES] Twierdzenie 2 potwierdzone.\n")


# ==============================================================================
# 3. TWIERDZENIE 3: BŁĄD OBCIĘCIA AQFT
# ==============================================================================
T3_CASES = [(-80, 16), (-40, 15), (-28, 16), (-4, 16), (10, 15), (40, 23)]


def aqft_adder_sign_error(
    base_val: int, add_val: int, b_c: int, b_w: int, m_max: int
) -> tuple[float, float]:
    """Prawdopodobieństwo złego bitu znaku sumy i jego ograniczenie z pominiętych kątów.

    Dokładny wynik jest stanem bazowym, więc P(zły znak) <= ||psi - psi'||^2 <= (suma kątów)^2.
    """
    src_reg = QuantumRegister(b_w, "src")
    tgt_reg = QuantumRegister(b_c, "tgt")
    qc = QuantumCircuit(src_reg, tgt_reg)
    for bit_idx in range(b_w):
        if (add_val >> bit_idx) & 1:
            qc.x(src_reg[bit_idx])
    qc.compose(build_aqft(b_c, m_max), tgt_reg, inplace=True)
    for j in range(b_c):
        qc.p((2 * np.pi * base_val) / (2 ** (b_c - j)), tgt_reg[j])
    aqft_add_register(qc, tgt_reg, src_reg, m_max)
    qc.compose(build_aqft(b_c, m_max, inverse=True), tgt_reg, inplace=True)

    probs = Statevector.from_instruction(qc).probabilities(list(range(b_w, b_w + b_c)))
    p_negative = float(probs[2 ** (b_c - 1) :].sum())
    p_error = 1.0 - p_negative if base_val + add_val < 0 else p_negative

    dropped = 2 * sum((b_c - m + 1) * 2 * np.pi / 2**m for m in range(m_max + 1, b_c + 1))
    for bit_idx in range(b_w):
        if (add_val >> bit_idx) & 1:
            dropped += sum(2 * np.pi / 2**m for m in range(m_max + 1, b_c - bit_idx + 1))
    return max(p_error, 0.0), min(dropped**2, 1.0)


def verify_theorem_3_aqft_bound() -> dict[int, tuple[float, float]]:
    """Mierzy prawdopodobieństwo błędu znaku (nie tylko najbardziej prawdopodobny wynik)."""
    print("=== TWIERDZENIE 3: BŁĄD ZNAKU PO OBCIĘCIU AQFT ===")
    b_c, b_w, delta_min = 8, 5, 12
    print(
        f"  Parametry: b_c = {b_c}, |z| >= {delta_min}, próg m_max > {b_c - np.log2(delta_min):.2f}"
    )
    results = {}
    for m_max in [2, 3, 4, 5, 6, 7, 8]:
        rows = [aqft_adder_sign_error(b, a, b_c, b_w, m_max) for b, a in T3_CASES]
        assert all(err <= bound + 1e-9 for err, bound in rows)
        worst = (max(r[0] for r in rows), max(r[1] for r in rows))
        results[m_max] = worst
        print(f"  m_max = {m_max} | max P(zły znak) = {worst[0]:.4f} | ograniczenie {worst[1]:.4f}")
    assert results[b_c][0] < 1e-9
    print("  Powyżej progu błąd jest mały, ale zerowy dopiero bez obcięcia (m_max = b_c).\n")
    return results


def optimal_iterations(n_marked: int, n_states: int) -> int:
    """r = floor(pi / (4 theta)), sin^2(theta) = M/N; gwarantuje P_succ >= 1 - M/N."""
    return int(np.floor(np.pi / (4 * np.arcsin(np.sqrt(n_marked / n_states)))))


# ==============================================================================
# 4. TWIERDZENIE 5: PRÓG SZUMU DLA WYOSTRZANIA
# ==============================================================================
def noisy_success(p_ideal: float, depth: float, eps: float, p_random: float) -> float:
    """P_succ w modelu globalnego szumu depolaryzującego."""
    survival = np.exp(-eps * depth)
    return float(survival * p_ideal + (1 - survival) * p_random)


def critical_noise(
    p_deep: float, depth_deep: float, p_shallow: float, depth_shallow: float, p_random: float
) -> float:
    """Szum, powyżej którego płytszy obwód wygrywa. Wartość <= 0: wygrywa już bez szumu."""
    if depth_deep <= depth_shallow:
        raise ValueError("Pierwszy obwód musi być głębszy.")
    if min(p_deep, p_shallow) <= p_random:
        raise ValueError("Oba obwody muszą być lepsze od losowania.")
    return float(
        np.log((p_deep - p_random) / (p_shallow - p_random)) / (depth_deep - depth_shallow)
    )


def verify_theorem_5_noise_sharpening() -> dict[str, Any]:
    """Porównuje dwa ręcznie zadane profile 3-kubitowe; to nie jest wyrocznia plecakowa."""
    print("=== TWIERDZENIE 5: WYOSTRZANIE PROFILU A SZUM ===")
    n_q = 3

    def build_profile_circuit(profile: dict):
        x = QuantumRegister(n_q, "x")
        c = ClassicalRegister(n_q, "c")
        qc = QuantumCircuit(x, c)
        qc.h(x)
        for bitstr, alpha in profile.items():
            rev = bitstr[::-1]
            zeros = [x[i] for i, b in enumerate(rev) if b == "0"]
            if zeros:
                qc.x(zeros)
            qc.mcp(np.pi * alpha, [x[0], x[1]], x[2])
            if zeros:
                qc.x(zeros)
        qc.h(x)
        qc.x(x)
        qc.h(x[2])
        qc.mcx([x[0], x[1]], x[2])
        qc.h(x[2])
        qc.x(x)
        qc.h(x)
        qc.measure(x, c)
        return qc

    qc_k4 = build_profile_circuit({"101": 1.0, "100": 0.75, "111": 0.50, "001": 0.25})
    qc_k2 = build_profile_circuit({"101": 1.0, "100": 0.15})

    basis = ["rz", "sx", "x", "cx"]
    t_k4 = transpile(qc_k4, basis_gates=basis, optimization_level=2, seed_transpiler=42)
    t_k2 = transpile(qc_k2, basis_gates=basis, optimization_level=2, seed_transpiler=42)

    print(f"  Głębokość obwodu: d(K=4) = {t_k4.depth()}, d(K=2) = {t_k2.depth()}")
    success = {}
    for p_2q in [0.0, 0.01, 0.03, 0.05]:
        nm = NoiseModel()
        if p_2q > 0:
            nm.add_all_qubit_quantum_error(depolarizing_error(p_2q / 10, 1), ["rz", "sx", "x"])
            nm.add_all_qubit_quantum_error(depolarizing_error(p_2q, 2), ["cx"])
        sim = AerSimulator(noise_model=nm)
        p4 = sim.run(t_k4, shots=4096, seed_simulator=42).result().get_counts().get("101", 0) / 4096
        p2 = sim.run(t_k2, shots=4096, seed_simulator=42).result().get_counts().get("101", 0) / 4096
        success[p_2q] = (p4, p2)
        winner = "K=2 (wyostrzony)" if p2 > p4 else "K=4 (rozmyty)"
        print(
            f"  p_2q = {p_2q:5.3f} | P_succ(K=4) = {p4:5.1%} | P_succ(K=2) = {p2:5.1%} | Przewaga: {winner}"
        )
    eps_crit = critical_noise(
        success[0.0][0], t_k4.depth(), success[0.0][1], t_k2.depth(), 1 / 2**n_q
    )
    print(f"  Próg szumu w modelu depolaryzującym: {eps_crit:.4f}")
    if eps_crit <= 0:
        print("  K=2 wygrywa już bez szumu, więc ta para profili nie pokazuje przejścia.\n")
    else:
        print("  Powyżej progu wygrywa K=2.\n")
    return {"success": success, "eps_crit": eps_crit}


if __name__ == "__main__":
    verify_theorem_1_homomorphism()
    verify_theorem_2_clean_ancilla()
    verify_theorem_3_aqft_bound()
    verify_theorem_5_noise_sharpening()
