# Password Security Risk Assessment

**Author:** LaVallia J. Garrison  
**Date:** December 28, 2026  
**Assessment ID:** RISK-001  
**Environment:** Simulated cybersecurity lab

## 1. Executive Summary

This assessment evaluates the security risks associated with unsalted password hashing and demonstrates how salting and key stretching improve password security.

Three Python scripts were developed and tested to demonstrate vulnerabilities, implement security controls, and validate password verification.

## 2. Risk Identification

| Category | Finding |
|---|---|
| Asset | Employee credentials |
| Vulnerability | Unsalted SHA-256 password hashes |
| Threat | Rainbow table and password-guessing attacks |
| Business Impact | Unauthorized access, credential compromise, and potential exposure of sensitive information |
| Inherent Risk | High (illustrative) |
| Remediation Priority | High |

## 3. Security Controls

The following preventive technical controls were implemented within the simulated environment:

- Randomly generated 16-byte salts.
- PBKDF2-HMAC-SHA256 password hashing.
- A computational work factor of 600,000 iterations.
- Timing-resistant hash comparison.
- Password verification.

## 4. Control Effectiveness Testing

| Test ID | Test Description | Expected | Actual | Status |
|---|---|---|---|---|
| TC-001 | Identical unsalted hashes | True | True | Pass |
| TC-002 | Identical salted hashes | False | False | Pass |
| TC-003A | Correct password verification | True | True | Pass |
| TC-003B | Incorrect password verification | False | False | Pass |

All test conditions produced the expected results.

## 5. Residual Risk

Although the implemented controls reduce exposure to precomputed password attacks and increase the computational cost of password guessing, risks remain.

These include weak passwords, phishing, credential theft, and unauthorized access.

Additional controls are recommended before production deployment.

## 6. Recommendations

- Implement multifactor authentication (MFA).
- Enforce appropriate password security policies.
- Implement authentication rate limiting.
- Monitor suspicious authentication activity.
- Conduct periodic security assessments.
- Review password-hashing configurations regularly.

## 7. Conclusion

The simulated assessment demonstrated the risks associated with unsalted password hashes and validated the expected behavior of selected password security controls.

This project demonstrates foundational knowledge of cryptography, risk identification, security control implementation, and control effectiveness testing.

**Assessment status:** Laboratory testing completed.

**Disclaimer:** This project uses fictional credentials and is intended for educational purposes. It does not represent a production authentication system or a formal organizational security audit.
