
# Password Security Lab

### Cybersecurity | Cryptography | GRC

**Author:** LaVallia J. Garrison  
**Completed:** December 28, 2026  
**Language:** Python

## Project Overview

This cybersecurity lab demonstrates the risks associated with insecure password storage and evaluates the effectiveness of password hashing, salting, and key stretching as preventive technical security controls.

The project combines hands-on Python implementation with Governance, Risk and Compliance (GRC) principles, including vulnerability identification, risk assessment, remediation, and control effectiveness testing.

## Project Objectives

- Demonstrate vulnerabilities associated with unsalted password hashes.
- Evaluate the effectiveness of randomly generated salts.
- Implement PBKDF2 password hashing and verification.
- Identify potential business and security risks.
- Document security controls and supporting test evidence.

## Technologies Used

- Python 3
- SHA-256 (Secure Hash Algorithm)
- PBKDF2 (Password-Based Key Derivation Function 2)
- HMAC (Hash-based Message Authentication Code)
- Python hashlib, secrets, and hmac libraries
- GitHub
- Markdown

## Repository Structure

| File | Description |
|---|---|
| 01_hashing_demo.py | Demonstrates unsalted password hashing |
| 02_salting_demo.py | Demonstrates randomly salted password hashing |
| 03_secure_password_storage.py | Demonstrates PBKDF2 password hashing and verification |
| RISK_ASSESSMENT.md | Documents security risks, controls, and testing results |

## Security Control Comparison

| Security Feature | Unsalted SHA-256 | Salted SHA-256 | PBKDF2 |
|---|---|---|---|
| Password hashing | Yes | Yes | Yes |
| Random salts | No | Yes | Yes |
| Key stretching | No | No | Yes |
| Rainbow table resistance | Poor | Improved | Improved |
| Password verification | No | No | Yes |
| Timing-resistant comparison | No | No | Yes |

## Test Results

| Test ID | Test Condition | Expected | Actual | Status |
|---|---|---|---|---|
| TC-001 | Identical unsalted hashes | True | True | PASS |
| TC-002 | Identical salted hashes | False | False | PASS |
| TC-003A | Correct password verification | True | True | PASS |
| TC-003B | Incorrect password verification | False | False | PASS |

**Overall Result: 4 of 4 test conditions passed.**

## GRC Application

This project demonstrates the following GRC competencies:

- Security risk identification
- Vulnerability assessment
- Preventive technical controls
- Control implementation
- Control effectiveness testing
- Residual risk identification
- Remediation recommendations
- Security documentation

For detailed findings, see the [Password Security Risk Assessment](RISK_ASSESSMENT.md).

## How to Run

Python 3 is required. No external packages are needed.

Run each script independently:

```bash
python 01_hashing_demo.py
python 02_salting_demo.py
python 03_secure_password_storage.py
```

## Key Takeaways

Identical passwords produce identical hashes when unique salts are not implemented.

Salting mitigates precomputed password attacks, while key stretching increases the computational cost of password guessing.

Effective cybersecurity requires not only implementing security controls but also validating and documenting their effectiveness.

## Limitations

This project is an educational simulation using fictional credentials. It is not a production authentication system or a formal security audit.

Additional controls, including multifactor authentication, secure persistent storage, rate limiting, and monitoring, would be necessary in a production environment.

## Author

**LaVallia J. Garrison**

Training Specialist | Aspiring GRC and AI Governance Professional

Professional interests include cybersecurity, healthcare compliance, risk management, cloud security, and AI governance.

## License

This project is licensed under the MIT License.

