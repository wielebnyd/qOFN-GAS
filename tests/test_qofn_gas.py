"""Tests for qOFN-GAS package."""

import numpy as np
import pytest

# Import the modules to test
from qofn_gas.verify_qofn_theorems import (
    build_aqft,
    aqft_add_register,
    verify_theorem_1_homomorphism,
    verify_theorem_2_clean_ancilla,
    verify_theorem_3_aqft_bound,
    verify_theorem_5_noise_sharpening,
)
from qofn_gas.knapsack_qofn_benchmark import (
    build_aqft as build_aqft_knapsack,
    aqft_add_constant,
    compute_strictly_positive_flag,
    eval_cost_exact,
    items_knapsack,
    CAPACITY_W,
    SCALE,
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
        from qiskit import QuantumRegister, QuantumCircuit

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
    """Tests for Theorem 3: AQFT truncation bound."""

    def test_aqft_threshold(self):
        """Test m_max > b_c - log2(delta_min) threshold."""
        verify_theorem_3_aqft_bound()  # Checks sign errors = 0 for m_max >= 5


class TestTheorem5NoiseResilience:
    """Tests for Theorem 5: Noise resilience."""

    def test_sharpening_improves_noisy(self):
        """Test K=2 outperforms K=4 under noise."""
        verify_theorem_5_noise_sharpening()  # Checks P_succ(K=2) > P_succ(K=4) for p_2q > 0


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
            bits,
            active_levels=[0, 1, 2, 3],
            penalty_weights=[2, 4, 4, 4],
            lambda_dir=1
        )
        # Should be higher than P1+P2 due to penalties
        bits_safe = [0, 1, 1, 0]
        cost_safe = eval_cost_exact(
            bits_safe,
            active_levels=[0, 1, 2, 3],
            penalty_weights=[2, 4, 4, 4],
            lambda_dir=1
        )
        assert cost > cost_safe  # P0+P1 penalized more


class TestComputeStrictlyPositiveFlag:
    """Tests for U2 strictly positive flag."""

    def test_flag_logic(self):
        """Test flag correctly identifies positive numbers in U2."""
        from qiskit import QuantumRegister, QuantumCircuit
        from qiskit.quantum_info import Statevector

        # Test positive number (e.g., 5 in 4-bit U2 = 0101)
        w_reg = QuantumRegister(4, "w")
        flag = QuantumRegister(1, "f")
        qc = QuantumCircuit(w_reg, flag)

        # Prepare |5⟩ = |0101⟩ (MSB first: 0 1 0 1)
        qc.x(w_reg[1])  # bit 1
        qc.x(w_reg[3])  # bit 3

        compute_strictly_positive_flag(qc, w_reg, flag[0])

        sv = Statevector.from_instruction(qc)
        # Flag should be |1⟩ for positive
        probs = sv.probabilities_dict([4])  # flag is qubit 4
        assert probs.get("1", 0) > 0.99

        # Test negative number (e.g., -3 in 4-bit U2 = 1101)
        qc2 = QuantumCircuit(w_reg, flag)
        qc2.x(w_reg[0])  # MSB = 1 (negative)
        qc2.x(w_reg[2])  # bit 2
        qc2.x(w_reg[3])  # bit 3
        # -3 = 1101 in 4-bit U2

        compute_strictly_positive_flag(qc2, w_reg, flag[0])

        sv2 = Statevector.from_instruction(qc2)
        probs2 = sv2.probabilities_dict([4])
        assert probs2.get("0", 0) > 0.99  # Flag should be 0 for negative

        # Test zero
        qc3 = QuantumCircuit(w_reg, flag)
        # All zeros = 0
        compute_strictly_positive_flag(qc3, w_reg, flag[0])

        sv3 = Statevector.from_instruction(qc3)
        probs3 = sv3.probabilities_dict([4])
        assert probs3.get("0", 0) > 0.99  # Flag should be 0 for zero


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