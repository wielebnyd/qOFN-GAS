# Experiment results

## 1. Main example: a portfolio driven by one interest rate

Five projects need capital that depends on a **common** interest-rate change (−3 to +3 pp); the budget is PLN 13 million. The level α sets the size of the change, branch `f` is a fall and `g` a rise. OFN addition therefore sums capital within the same scenario.

![Capital needed by the selected portfolios](../img/rate_portfolio_capital.png)

| Method (same oracle and penalty rule) | Selection | Profit | **Risk** | Qubits | CX/iter |
|---|---|---|---|---|---|
| Grover, nominal weights | A+C | 26 | 50.0% | 19 | 957 |
| Grover, mean weights | B+C | 25 | 36.7% | 22 | 1,465 |
| qOFN-GAS, K=2 | C+D | 24 | 37.5% | 21 | 3,781 |
| **qOFN-GAS, K=4** | **A+B** | **23** | **0.0%** | 22 | 7,689 |

Projects A and B offset each other: when one needs more capital, the other needs less. A single weight per project cannot express this. Even with a freely chosen budget margin, nominal weights reach a risk-free profit of at most 14, and mean or worst-case weights 17, against **23** for K=4. Intermediate levels matter because project C peaks at +2 pp, which K=2 does not see.

### Where qOFN-GAS does better, and where it does not

![Advantage of K=4 against the share of the common factor](../img/rate_portfolio_map.png)

300 random 8-project portfolios per point, compared at the same average risk of 5%:

| Conditions | K=4 vs Grover (nominal / mean) | K=4 vs K=2 |
|---|---|---|
| Common rate, capped projects | **+7.5% / +4.9%** | **+5.7%** |
| Common rate, offsetting projects | **+5.6% / +5.6%** | 0% |
| Common rate, debt and fixed only | **+3.5% / +3.5%** | 0% |
| Independent rate for each project | −1.7% to −3.3% | 0% to +1.0% |

- **Use qOFN-GAS** when about 75% or more of the risk comes from a common factor.
- **Use K≥3** when profiles peak inside the range; for monotone profiles K=2 is enough.
- **Do not use it** for independent factors: Grover with mean weights is then better and cheaper.

**Limitations.** The instance is illustrative and chosen to show the mechanism; the random portfolios come from a generator, not market data. Optimizing over 200 joint scenarios matches K=4, so the advantage is in the risk model relative to Grover with one weight per item, not over classical methods in general. This example is not investment advice.

Reproduce with `python -m qofn_gas.rate_portfolio_benchmark` (about 2 min); figures: `python tools/plot_rate_portfolio.py`.

## 2. Checks of the theorems

`python -m qofn_gas.verify_qofn_theorems`

| Check | Result |
|---|---|
| Theorem 1: error of +, −, ·, scaling | 0 |
| Theorem 2: return of work registers to \|0⟩ | 1.000000000000 |
| Full oracle of the portfolio and knapsack models | 0 wrong signs, clean registers |

**AQFT truncation** (8-bit adder, \|z\| ≥ 12, largest probability of a wrong sign over six cases):

| m_max | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| P(wrong sign) | 0.2449 | 0.0649 | 0.0247 | 0.0068 | 0.0006 | < 0.0001 | 0 |

**Noise demonstration** (two hand-set 3-qubit phase profiles, not the qOFN oracle; depths 69 and 42):

| Two-qubit error | 0 | 0.01 | 0.03 | 0.05 |
|---|---|---|---|---|
| P_succ, 4 levels | 44.2% | 35.3% | 24.2% | 18.4% |
| P_succ, 2 levels | 77.6% | 66.2% | 48.5% | 36.3% |

The two-level profile already wins without noise, so this demonstration shows no transition.

## 3. Query counts

Random costs, ideal oracle; mean number of queries until the optimum is found:

| N | 2⁴ | 2⁶ | 2⁸ | 2¹⁰ |
|---|---|---|---|---|
| GAS | 6.3 | 15.4 | 35.2 | 76.2 |
| Random search without repetition | 9.0 | 30.6 | 133.2 | 454.3 |

This confirms the known scaling of Grover search. It ignores gate cost and classical algorithms that use the structure of the problem.

## 4. Knapsack from version 1.0.0, after corrections

`python -m qofn_gas.knapsack_qofn_benchmark`

| Method | Selection | Profit | Risk | Qubits | CX/iter |
|---|---|---|---|---|---|
| GAS, crisp weights | P0+P1 | 30 | 72.4% | 23 | 1601 |
| GAS + K=2, penalties [2,4] | P0+P1 | 30 | 72.4% | 22 | 4021 |
| GAS + K=2, penalties [5,9] | P1+P2 | 26 | 9.6% | 23 | 4717 |
| GAS + K=4, penalties [2,4,4,4] | P1+P2 | 26 | 9.6% | 24 | 9603 |

With equal total penalty K=2 and K=4 select the same set. A classical knapsack on mean weights also selects P1+P2. This instance therefore does not show an advantage of K=4, and the portfolio replaced it as the main example. Risk is computed from the same profiles as the cost, so it is not independent validation.
