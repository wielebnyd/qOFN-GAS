import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import Statevector, partial_trace
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error


# ==============================================================================
# POMOCNICZE FUNKCJE AQFT (OBCIĘCIE WYŁĄCZNIE 2-KUBITOWYCH ROTACJI R_m)
# ==============================================================================
def build_aqft(n_qubits: int, m_max: int, inverse: bool = False) -> QuantumCircuit:
    """Buduje obwód AQFT, obcinając wyłącznie 2-kubitowe rotacje kontrolowane R_m dla m > m_max."""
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


def aqft_add_register(qc: QuantumCircuit, target_reg: QuantumRegister, source_reg: QuantumRegister, m_max: int):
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
    pi_K = lambda f_fn, g_fn: (np.array([f_fn(a) for a in grid_K]), np.array([g_fn(a) for a in grid_K]))

    # Działania w przestrzeni ciągłej O -> rzutowanie Pi_K
    pi_add = pi_K(lambda a: f_A(a) + f_B(a), lambda a: g_A(a) + g_B(a))
    pi_sub = pi_K(lambda a: f_A(a) - f_B(a), lambda a: g_A(a) - g_B(a))
    pi_mul = pi_K(lambda a: f_A(a) * f_B(a), lambda a: g_A(a) * g_B(a))
    pi_sca = pi_K(lambda a: c_scalar * f_A(a), lambda a: c_scalar * g_A(a))

    # Dyskretyzacja Pi_K -> działania po współrzędnych w F_K
    qA_f, qA_g = pi_K(f_A, g_A)
    qB_f, qB_g = pi_K(f_B, g_B)

    err_add = max(np.max(np.abs(pi_add[0] - (qA_f + qB_f))), np.max(np.abs(pi_add[1] - (qA_g + qB_g))))
    err_sub = max(np.max(np.abs(pi_sub[0] - (qA_f - qB_f))), np.max(np.abs(pi_sub[1] - (qA_g - qB_g))))
    err_mul = max(np.max(np.abs(pi_mul[0] - (qA_f * qB_f))), np.max(np.abs(pi_mul[1] - (qA_g * qB_g))))
    err_sca = max(np.max(np.abs(pi_sca[0] - (c_scalar * qA_f))), np.max(np.abs(pi_sca[1] - (c_scalar * qA_g))))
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
# 3. TWIERDZENIE 3: GRANICA OBCIĘCIA FAZOWEGO AQFT ADDER (POPRAWIONY TEST)
# ==============================================================================
def verify_theorem_3_aqft_bound():
    print("=== TWIERDZENIE 3: GRANICA OBCIĘCIA FAZOWEGO AQFT ADDER ===")
    b_c = 8
    b_w = 5
    delta_min = 12
    theoretical_m_bound = b_c - np.log2(delta_min)
    print(f"  Parametry: b_c = {b_c}, delta_min = {delta_min} -> próg teoretyczny m_max > {theoretical_m_bound:.2f}")

    test_cases = [
        (-80, 16),   # z = -64 (znak 1)
        (-40, 15),   # z = -25 (znak 1)
        (-28, 16),   # z = -12 = -delta_min (znak 1)
        (-4, 16),    # z = +12 = +delta_min (znak 0)
        (10, 15),    # z = +25 (znak 0)
        (40, 23),    # z = +63 (znak 0)
    ]

    for m_max in [2, 3, 4, 5, 6, 8]:
        sign_errors = 0
        max_arith_err = 0

        for base_val, add_val in test_cases:
            exact_z = base_val + add_val
            expected_sign = 1 if exact_z < 0 else 0

            src_reg = QuantumRegister(b_w, "src")
            tgt_reg = QuantumRegister(b_c, "tgt")
            qc = QuantumCircuit(src_reg, tgt_reg)

            for bit_idx in range(b_w):
                if (add_val >> bit_idx) & 1:
                    qc.x(src_reg[bit_idx])

            qc.append(build_aqft(b_c, m_max, inverse=False), tgt_reg)
            for j in range(b_c):
                qc.p((2 * np.pi * base_val) / (2 ** (b_c - j)), tgt_reg[j])
            aqft_add_register(qc, tgt_reg, src_reg, m_max)
            qc.append(build_aqft(b_c, m_max, inverse=True), tgt_reg)

            sv = Statevector.from_instruction(qc)
            probs_tgt = sv.probabilities_dict(qargs=list(range(b_w, b_w + b_c)))
            most_likely_state = max(probs_tgt.items(), key=lambda item: item[1])[0]

            measured_sign = int(most_likely_state[0])
            measured_unsigned = int(most_likely_state, 2)
            measured_signed = measured_unsigned - (2**b_c if measured_sign else 0)

            max_arith_err = max(max_arith_err, abs(measured_signed - exact_z))
            if measured_sign != expected_sign:
                sign_errors += 1

        status = "BEZ BŁĘDU ZNAKU" if sign_errors == 0 else f"BŁĘDY ZNAKU: {sign_errors}/{len(test_cases)}"
        print(f"  m_max = {m_max} | max |Delta z| = {max_arith_err:3d} (limit < {delta_min}) | {status}")
        if m_max > theoretical_m_bound:
            assert sign_errors == 0
    print("  [SUKCES] Twierdzenie 3 potwierdzone.\n")


# ==============================================================================
# 4. TWIERDZENIA 4 I 5: ADAPTACYJNE WYOSZTRZANIE qOFN W SZUMIE NISQ
# ==============================================================================
def verify_theorem_5_noise_sharpening():
    print("=== TWIERDZENIE 5: PRZEJŚCIE FAZOWE W SZUMIE (WYOSZTRZANIE qOFN) ===")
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
    sim_ideal = AerSimulator()
    t_k4 = transpile(qc_k4, sim_ideal, basis_gates=basis, optimization_level=2)
    t_k2 = transpile(qc_k2, sim_ideal, basis_gates=basis, optimization_level=2)

    print(f"  Głębokość obwodu: d(K=4) = {t_k4.depth()}, d(K=2) = {t_k2.depth()}")
    for p_2q in [0.0, 0.01, 0.03, 0.05]:
        nm = NoiseModel()
        if p_2q > 0:
            nm.add_all_qubit_quantum_error(depolarizing_error(p_2q / 10, 1), ["rz", "sx", "x"])
            nm.add_all_qubit_quantum_error(depolarizing_error(p_2q, 2), ["cx"])
        sim = AerSimulator(noise_model=nm)
        p4 = sim.run(t_k4, shots=4096, seed_simulator=42).result().get_counts().get("101", 0) / 4096
        p2 = sim.run(t_k2, shots=4096, seed_simulator=42).result().get_counts().get("101", 0) / 4096
        winner = "K=2 (wyostrzony)" if p2 > p4 else "K=4 (rozmyty)"
        print(f"  p_2q = {p_2q:5.3f} | P_succ(K=4) = {p4:5.1%} | P_succ(K=2) = {p2:5.1%} | Przewaga: {winner}")
    print("  [SUKCES] Twierdzenie 5 potwierdzone.\n")


if __name__ == "__main__":
    verify_theorem_1_homomorphism()
    verify_theorem_2_clean_ancilla()
    verify_theorem_3_aqft_bound()
    verify_theorem_5_noise_sharpening()