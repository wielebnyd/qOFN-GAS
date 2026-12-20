# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 2.0.x   | ✅ Yes             |
| < 2.0   | No                 |

## Reporting a Vulnerability

This is a research/academic project with no production deployment, user data, or network services. However, we take security seriously.

If you discover a security vulnerability, please report it responsibly:

1. **Email**: dawid.ewald@pbs.edu.pl
2. **Subject**: `[SECURITY] qOFN-GAS - Brief description`
3. **Include**:
   - Description of the vulnerability
   - Steps to reproduce (if applicable)
   - Potential impact
   - Suggested fix (if any)

We will acknowledge receipt within 48 hours and provide a timeline for assessment.

## Scope

This project is a **quantum algorithm simulator** running locally via Qiskit Aer. It:
- Does not connect to external networks (except optional IBM Quantum if configured by user)
- Does not process user-provided sensitive data
- Does not execute arbitrary code
- Has no authentication or authorization mechanisms

## Known Considerations

### Dependency Security
- Uses `qiskit`, `qiskit-aer`, `numpy` — keep updated via `pip install --upgrade`
- Run `pip audit` periodically

### Computational Resources
- 24-qubit simulation requires about 1 GB RAM
- Maliciously crafted inputs could cause excessive memory/CPU usage (DoS)
- Not a concern for intended research use

### Quantum-Specific
- No QPU credentials stored in repo
- If you configure IBM Quantum, use environment variables or secure credential storage
- Never commit API tokens

## Disclosure Timeline

1. **Day 0**: Vulnerability reported
2. **Day 1-2**: Acknowledgment and initial assessment
3. **Day 7**: Status update (confirmed/rejected/need info)
4. **Day 30**: Fix released (if confirmed) or rationale published
5. **Day 30+**: Public disclosure (coordinated)

## Out of Scope

- Theoretical correctness of quantum algorithms (use Issues for discussion)
- Numerical precision beyond documented tolerances (1e-12 vs Qiskit)
- Hardware-specific behavior on real QPUs
