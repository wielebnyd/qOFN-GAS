"""Tests for qOFN-GAS package."""

import numpy as np
import pytest

from qofn_gas.knapsack_qofn_benchmark import (
    AQFT_M_MAX,
    CAPACITY_W,
    QOFN_MODEL,
    SCALE,
    VOFN_MATCHED_MODEL,
    VOFN_MODEL,
    CostModel,
    aqft_add_constant,
    build_diffuser,
    build_qofn_gas_oracle,
    classical_knapsack,
    compare_query_counts,
    compute_strictly_positive_flag,
    crisp_model,
    eval_cost_exact,
    grover_adaptive_search,
    grover_success_probability,
    index_to_bits,
    item_weights,
    items_knapsack,
    run_quantum_gas,
    signed_width,
    simulate_oracle,
    truncated_angle,
)

# Import the modules to test
from qofn_gas.verify_qofn_theorems import (
    aqft_add_register,
    build_aqft,
    critical_noise,
    noisy_success,
    optimal_iterations,
    verify_theorem_1_homomorphism,
    verify_theorem_2_clean_ancilla,
    verify_theorem_3_aqft_bound,
    verify_theorem_5_noise_sharpening,
)


class TestAQFT:
    """Tests for AQFT construction."""

    def test_build_aqft_basic(self):
        """Test AQFT circuit construction."""
        qc = build_aqft(3, m_max=2)
        assert qc.num_qubits == 3
        assert qc.name == "AQFT_3_m2"

    def test_build_aqft_inverse(self):
        """Test inverse AQFT."""
        qc = build_aqft(3, m_max=2, inverse=True)
        assert qc.num_qubits == 3

    def test_aqft_add_register(self):
        """Test AQFT register addition."""
        from qiskit import QuantumCircuit, QuantumRegister

        target = QuantumRegister(4, "t")
        source = QuantumRegister(3, "s")
        qc = QuantumCircuit(target, source)
        aqft_add_register(qc, target, source, m_max=3)
        assert qc.num_qubits == 7


class TestTheorem1Homomorphism:
    """Tests for Theorem 1: Algebraic homomorphism."""

    def test_homomorphism_addition(self):
        """Test that Π_K preserves addition exactly."""
        # This is verified by verify_theorem_1_homomorphism
        # which checks error = 0.00e+00
        verify_theorem_1_homomorphism()  # Should not raise

    def test_no_uncertainty_swelling(self):
        """Test A ⊖ A = 0 (no support width expansion)."""
        verify_theorem_1_homomorphism()  # Checks swelling_err = 0.00e+00


class TestTheorem2CleanAncilla:
    """Tests for Theorem 2: Clean ancilla."""

    def test_oracle_reversibility(self):
        """Test oracle returns work registers to |0⟩."""
        verify_theorem_2_clean_ancilla()  # Checks fidelity = 1.0


class TestTheorem3AQFTBound:
    """Tests for Theorem 3: AQFT truncation error and Grover success bound."""

    def test_sign_error_probability(self):
        """The test must tell a coarse truncation from a fine one."""
        results = verify_theorem_3_aqft_bound()  # also checks error <= analytic bound
        assert results[2][0] > 0.1
        assert results[5][0] < 0.02
        assert results[8][0] < 1e-9
        errors = [results[m][0] for m in sorted(results)]
        assert errors == sorted(errors, reverse=True)

    @pytest.mark.parametrize("n_states", [4, 16, 64, 256])
    def test_grover_success_bound(self, n_states):
        """P_succ >= 1 - M/N holds for r = floor(pi / (4 theta))."""
        for m in range(1, n_states):
            r = optimal_iterations(m, n_states)
            assert grover_success_probability(m, n_states, r) >= 1 - m / n_states - 1e-12

    def test_sqrt_iteration_formula_is_not_sufficient(self):
        """r = floor(pi/4 sqrt(N/M)) breaks the bound for N=16, M=9."""
        r = int(np.floor(np.pi / 4 * np.sqrt(16 / 9)))
        assert grover_success_probability(9, 16, r) < 1 - 9 / 16


class TestTheorem5NoiseResilience:
    """Tests for Theorem 5: noise threshold for sharpening."""

    def test_threshold_separates_regimes(self):
        """Deeper circuit wins below the threshold, shallower one above it."""
        deep, shallow, base = (0.9, 70), (0.7, 42), 1 / 8
        eps = critical_noise(*deep, *shallow, base)
        assert eps > 0
        for factor, deep_wins in [(0.5, True), (2.0, False)]:
            p_deep = noisy_success(*deep, eps * factor, base)
            p_shallow = noisy_success(*shallow, eps * factor, base)
            assert (p_deep > p_shallow) is deep_wins

    def test_demo_profiles_show_no_transition(self):
        """In the bundled demo K=2 wins without noise, so the threshold is negative."""
        result = verify_theorem_5_noise_sharpening()
        assert result["success"][0.0][1] > result["success"][0.0][0]
        assert result["eps_crit"] < 0


class TestKnapsackProblem:
    """Tests for knapsack problem setup."""

    def test_items_defined(self):
        """Test all 4 items have required fields."""
        assert len(items_knapsack) == 4
        for item in items_knapsack:
            assert "name" in item
            assert "value" in item
            assert "nominal_w" in item
            assert "qofn_w" in item
            assert "f" in item["qofn_w"]
            assert "g" in item["qofn_w"]
            assert len(item["qofn_w"]["f"]) == 4  # K=4
            assert len(item["qofn_w"]["g"]) == 4

    def test_p0_risk_bulge(self):
        """Test P0 has risk bulge at intermediate α."""
        p0 = items_knapsack[0]
        # g at α=0.50 (index 1) and α=0.75 (index 2) > capacity/SCALE
        assert p0["qofn_w"]["g"][1] > 12  # 18 > 12
        assert p0["qofn_w"]["g"][2] > 12  # 19 > 12
        # But boundaries at limit
        assert p0["qofn_w"]["g"][0] == 12
        assert p0["qofn_w"]["g"][3] == 12

    def test_eval_cost_exact(self):
        """Test cost function evaluation."""
        # P0+P1 selection
        bits = [1, 1, 0, 0]
        cost = eval_cost_exact(
            bits, active_levels=[0, 1, 2, 3], penalty_weights=[2, 4, 4, 4], lambda_dir=1
        )
        # Should be higher than P1+P2 due to penalties
        bits_safe = [0, 1, 1, 0]
        cost_safe = eval_cost_exact(
            bits_safe, active_levels=[0, 1, 2, 3], penalty_weights=[2, 4, 4, 4], lambda_dir=1
        )
        assert cost > cost_safe  # P0+P1 penalized more


class TestDecisionModels:
    """Which subset each cost model and each classical baseline selects."""

    @staticmethod
    def selection(index):
        return tuple(i for i, b in enumerate(index_to_bits(index, 4)) if b)

    def test_cost_models(self):
        assert self.selection(QOFN_MODEL.all_costs().argmin()) == (1, 2)
        assert self.selection(VOFN_MODEL.all_costs().argmin()) == (0, 1)

    def test_matched_penalties_remove_k2_failure(self):
        """With equal total penalty K=2 picks the same subset as K=4."""
        assert sum(VOFN_MATCHED_MODEL.penalties) == sum(QOFN_MODEL.penalties)
        assert self.selection(VOFN_MATCHED_MODEL.all_costs().argmin()) == (1, 2)

    def test_crisp_model_matches_classical_optimum(self):
        costs = crisp_model().all_costs()
        assert costs.argmin() == classical_knapsack(item_weights("nominal"), 12)
        for m in range(16):
            bits = index_to_bits(m, 4)
            if np.dot(bits, item_weights("nominal")) > 12:
                assert costs[m] >= 0

    def test_mean_weight_baseline(self):
        assert self.selection(classical_knapsack(item_weights("mean"), 12)) == (1, 2)


class TestRegisterWidths:
    """No-overflow condition of Theorem 2."""

    def test_signed_width(self):
        assert signed_width(-256, 255) == 9
        assert signed_width(-256, 256) == 10
        assert signed_width(-257, 0) == 10

    @pytest.mark.parametrize("model", [QOFN_MODEL, VOFN_MODEL, VOFN_MATCHED_MODEL, crisp_model()])
    def test_registers_hold_every_value(self, model):
        _, b_c = model.register_widths()
        costs = model.all_costs()
        for y_best in {0, *costs[costs < 0].tolist()}:
            assert costs.min() - y_best >= -(2 ** (b_c - 1))
            assert costs.max() - y_best <= 2 ** (b_c - 1) - 1

    def test_qofn_instance_needs_11_bits(self):
        """Regression: 9 bits overflowed (max cost 684 > 255)."""
        assert QOFN_MODEL.all_costs().max() == 684
        assert QOFN_MODEL.register_widths() == (7, 11)

    def test_overflowing_threshold_is_rejected(self):
        with pytest.raises(ValueError, match="przepełnienie"):
            build_qofn_gas_oracle(QOFN_MODEL, y_best=-1000)


# Two-item instance: small enough to simulate the whole oracle in a unit test.
SMALL_MODEL = CostModel(
    items=[
        {"value": 3, "qofn_w": {"f": [2, 2], "g": [2, 4]}},
        {"value": 2, "qofn_w": {"f": [2, 1], "g": [1, 2]}},
    ],
    levels=[0, 1],
    penalties=[1, 2],
    capacity=3,
    scale=1,
)


class TestOracleCircuit:
    """Full-circuit tests against the classically computed predicate."""

    @pytest.mark.parametrize(
        "y_best", sorted({min(0, c) for c in SMALL_MODEL.all_costs().tolist()})
    )
    def test_marks_exactly_the_improving_states(self, y_best):
        report = simulate_oracle(SMALL_MODEL, y_best)
        assert report.wrong_signs == 0
        assert report.clean_probability == pytest.approx(1.0, abs=1e-9)
        ideal = grover_success_probability(int(report.expected.sum()), 4, 1)
        assert report.success_probability == pytest.approx(ideal, abs=1e-9)

    def test_truncation_respects_error_bound(self):
        exact = simulate_oracle(SMALL_MODEL, -1)
        assert exact.error_bound == 0.0
        _, b_c = SMALL_MODEL.register_widths()
        bounds = []
        for m_max in range(2, b_c + 1):
            report = simulate_oracle(SMALL_MODEL, -1, m_max)
            deviation = abs(report.success_probability - exact.success_probability)
            assert deviation <= 2 * report.error_bound + 1e-9
            assert 1 - report.clean_probability <= report.error_bound**2 + 1e-9
            bounds.append(report.error_bound)
        assert bounds == sorted(bounds, reverse=True)
        assert bounds[-1] == pytest.approx(0.0, abs=1e-12)

    def test_gas_on_circuit_finds_optimum(self):
        result = run_quantum_gas(SMALL_MODEL, seed=1)
        assert result.best_cost == SMALL_MODEL.all_costs().min()

    @pytest.mark.slow
    def test_full_knapsack_oracle(self):
        """24-qubit oracle of the published instance (about a minute, ~1 GB RAM)."""
        report = simulate_oracle(QOFN_MODEL, 0)
        assert report.is_exact
        assert report.success_probability == pytest.approx(
            grover_success_probability(6, 16, 1), abs=1e-6
        )


class TestConstantAdder:
    """Controlled constant addition in the Fourier basis."""

    def test_truncation_keeps_large_angles(self):
        """Regression: whole rotations with power > m_max used to be dropped."""
        assert truncated_angle(32, 6, 5) == pytest.approx(np.pi)
        assert truncated_angle(33, 6, 5) == pytest.approx(np.pi)
        assert truncated_angle(33, 6, None) == pytest.approx(2 * np.pi * 33 / 64)

    @pytest.mark.parametrize("value", [-7, -3, 0, 5, 7])
    @pytest.mark.parametrize("control", [0, 1])
    def test_exact_addition(self, value, control):
        from qiskit import QuantumCircuit, QuantumRegister
        from qiskit.quantum_info import Statevector

        ctrl, reg = QuantumRegister(1), QuantumRegister(4)
        qc = QuantumCircuit(ctrl, reg)
        if control:
            qc.x(ctrl)
        qc.compose(build_aqft(4, None), reg, inplace=True)
        dropped = aqft_add_constant(qc, reg, value, [ctrl[0]], AQFT_M_MAX)
        qc.compose(build_aqft(4, None, inverse=True), reg, inplace=True)
        probs = Statevector.from_instruction(qc).probabilities([1, 2, 3, 4])
        assert probs[(value * control) % 16] == pytest.approx(1.0)
        assert dropped == 0.0


class TestGroverAdaptiveSearch:
    """The search must profit from the oracle, not from exhaustive sampling."""

    def test_diffuser_matches_reduced_model(self):
        from qiskit.quantum_info import Operator

        matrix = Operator(build_diffuser(3)).data
        reduced = np.full((8, 8), 2 / 8) - np.eye(8)
        phase = matrix[0, 1] / reduced[0, 1]
        assert np.allclose(matrix, phase * reduced)

    def test_finds_optimum_with_high_probability(self):
        costs = QOFN_MODEL.all_costs()
        hits = sum(
            grover_adaptive_search(costs, np.random.default_rng(s)).best_cost == costs.min()
            for s in range(300)
        )
        assert hits / 300 > 0.9

    def test_oracle_matters(self):
        """A useless oracle (marks nothing) must do worse under the same budget."""
        costs = np.random.default_rng(3).permutation(256)
        good = bad = 0
        for s in range(200):
            good += grover_adaptive_search(costs, np.random.default_rng(s)).best_cost == 0
            bad += (
                grover_adaptive_search(
                    costs, np.random.default_rng(s), lambda y: np.zeros(256, dtype=bool)
                ).best_cost
                == 0
            )
        assert good > 2 * bad

    def test_budget_is_respected(self):
        costs = np.arange(16)
        result = grover_adaptive_search(costs, np.random.default_rng(0), query_budget=10)
        assert result.oracle_queries == 10
        assert result.best_cost == 0

    def test_query_count_scales_better_than_random_search(self):
        small, large = compare_query_counts([4, 10], trials=100)
        assert large["gas_success"] > 0.9
        assert large["gas"] / small["gas"] < 0.5 * large["random"] / small["random"]


class TestComputeStrictlyPositiveFlag:
    """Tests for U2 strictly positive flag."""

    @pytest.mark.parametrize("value", range(-8, 8))
    def test_flag_logic(self, value):
        """Flag is 1 exactly for positive 4-bit U2 numbers (w_reg[0] is the least bit)."""
        from qiskit import QuantumCircuit, QuantumRegister
        from qiskit.quantum_info import Statevector

        w_reg = QuantumRegister(4, "w")
        flag = QuantumRegister(1, "f")
        qc = QuantumCircuit(w_reg, flag)
        for i in range(4):
            if (value % 16) >> i & 1:
                qc.x(w_reg[i])
        compute_strictly_positive_flag(qc, w_reg, flag[0])
        probs = Statevector.from_instruction(qc).probabilities([4])
        assert probs[1] == pytest.approx(1.0 if value > 0 else 0.0)


class TestConstants:
    """Tests for constant values."""

    def test_capacity_and_scale(self):
        """Test capacity and scale values."""
        assert CAPACITY_W == 24  # 12 * 2
        assert SCALE == 2

    def test_alpha_levels(self):
        """Test alpha levels are correct."""
        from qofn_gas.knapsack_qofn_benchmark import ALPHA_LEVELS

        assert ALPHA_LEVELS == [0.25, 0.50, 0.75, 1.00]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
