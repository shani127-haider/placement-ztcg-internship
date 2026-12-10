# STRIDE Threat Model

## Placement SaaS Platform



**Document Type:** Security Threat Model

**Methodology:** STRIDE

**Version:** 1.0

**Status:** Initial Design Assessment

**Scope:** Authentication, Resume File Uploads, Employer Tenant Isolation, and Ed25519 Certificate Signing.



---



## 1. Executive Summary



This document presents a security threat assessment for a multi-tenant SaaS placement platform.



The platform allows candidates to create accounts, authenticate, upload resumes, and interact with employers. Employers can access candidate information according to their permissions and tenant membership.



The platform also provides digitally signed certificates using the Ed25519 digital signature algorithm.



The purpose of this threat model is to identify potential security threats, understand trust boundaries, evaluate risks, and recommend security controls based on the OWASP Application Security Verification Standard (ASVS).



The STRIDE methodology is used to analyze threats across six categories:



- Spoofing

- Tampering

- Repudiation

- Information Disclosure

- Denial of Service

- Elevation of Privilege



## 2. System Scope



This assessment covers four security-critical areas.



### 2.1 Authentication



Responsible for verifying the identities of candidates, employers, and administrators.



### 2.2 Resume File Uploads



Allows candidates to upload resumes in supported formats such as PDF and DOCX.



Uploaded files must be validated, scanned, and securely stored before authorized access is granted.



### 2.3 Employer Tenant Isolation



Ensures that employers can access only the information belonging to their own authorized tenant.



One employer must never be able to access another employer's private candidate records without authorization.



### 2.4 Ed25519 Certificate Signing



Provides digital signatures for certificates using an Ed25519 private key.



The corresponding public key is used to verify certificate signatures.



The private key must remain protected from unauthorized access and use.



## 3. System Actors



| Actor | Description |

|---|---|

| Candidate | Creates an account, logs in, and uploads resumes. |

| Employer | Logs in and accesses authorized candidate information. |

| Platform Administrator | Manages platform-level settings and privileged operations. |

| Authentication Service | Verifies user identity and manages sessions. |

| Application API | Processes application requests and enforces business rules. |

| Resume Scanner | Validates and scans uploaded files. |

| Signing Service | Performs authorized Ed25519 signing operations. |

| External Verifier | Uses a trusted public key to verify a certificate. |



## 4. Security Assumptions



The following assumptions define the architecture being assessed:



1\. All external application communication uses HTTPS.

2\. Users must authenticate before accessing protected resources.

3\. The platform supports multiple independent employer tenants.

4\. Tenant membership and user roles are verified on the server.

5\. Uploaded resumes are treated as untrusted input.

6\. Uploaded files are stored privately and scanned before release.

7\. The Ed25519 private key is stored in a protected key-management system.

8\. Administrative operations require stronger authentication and authorization.

9\. Security-relevant activities are recorded in protected audit logs.

10\. The application uses a trusted cryptographic library for signature generation and verification.





## 5. Security Objectives



The platform must maintain:



- Confidentiality of candidate and employer information.

- Integrity of uploaded resumes and signed certificates.

- Availability of authentication, upload, and signing services.

- Isolation between employer tenants.

- Accountability for administrative and signing operations.

- Protection of cryptographic private keys.



## 6. STRIDE Threat Register



The following table identifies 18 possible security threats. Each threat includes its likelihood, impact, priority, and recommended security controls.



### Risk Rating



- **Likelihood:** High, Medium, or Low â€” how likely the attack is.

- **Impact:** High, Medium, or Critical â€” how much damage it could cause.

- **P0:** Must be fixed before production.

- **P1:** Must be fixed before the affected feature goes live.

- **P2:** Moderate risk; fix according to the security plan.



These ratings are initial design estimates, not results of penetration testing.



### 6.1 Spoofing â€” Pretending to Be Someone Else



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T01 | An attacker steals an employer's password and logs in as that employer. | High | High | P0 | Enforce MFA, secure password hashing, login rate limiting, and suspicious-login detection. |

| T02 | An attacker steals a valid session token and reuses it to access an account. | Medium | High | P0 | Use short session lifetimes, secure token storage, token rotation, and server-side session revocation. |

| T03 | An attacker changes the tenant identity in a request to pretend to belong to another employer. | Medium | High | P0 | Derive tenant identity from the authenticated user's verified membership, not from client-submitted data. |



### 6.2 Tampering â€” Unauthorized Modification of Data



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T04 | An attacker uploads a polyglot resume file that behaves differently when processed by different systems. | Medium | High | P0 | Allow only approved file types, validate file signatures and structure, scan files, and keep uploads quarantined until approved. |

| T05 | An attacker changes a resume ID or tenant ID in an API request to modify another employer's data. | High | High | P0 | Perform server-side ownership and authorization checks on every read, update, and delete operation. |

| T06 | An attacker modifies certificate information after it has been signed. | Medium | High | P0 | Use a canonical certificate format and verify the Ed25519 signature before trusting certificate contents. |



### 6.3 Repudiation â€” Denying an Action Took Place



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T07 | An employer downloads a candidate's resume and later denies doing so. | Medium | Medium | P2 | Record the actor, tenant, resource, action, timestamp, and result in security logs. |

| T08 | An administrator changes user permissions and denies making the change. | Medium | High | P1 | Maintain protected audit logs recording the administrator, affected user, old permission, new permission, and timestamp. |

| T09 | A user denies requesting a certificate signature because the signing operation was not recorded properly. | Medium | High | P1 | Record the signing request ID, requesting user, certificate digest, key ID, result, and timestamp. |



### 6.4 Information Disclosure â€” Exposing Private Information



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T10 | Employer A accesses Employer B's candidate records by changing an object ID (IDOR). | High | High | P0 | Enforce tenant-scoped database queries and server-side authorization for every object request. |

| T11 | An attacker accesses private resumes through publicly accessible or predictable file URLs. | Medium | High | P0 | Store resumes in private object storage and require authorization before download. Use short-lived signed URLs where appropriate. |

| T12 | The Ed25519 private signing key is exposed through source code, logs, backups, or an insecure server. | Medium | Critical | P0 | Store private keys in a protected HSM/KMS or key vault. Restrict key access and prevent private-key export and logging. |



### 6.5 Denial of Service â€” Making the Service Unavailable



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T13 | An attacker uploads huge files or archive bombs to exhaust storage, memory, or scanning resources. | High | High | P0 | Enforce upload-size and unpacked-size limits, quotas, timeouts, and isolated scanning workers. |

| T14 | An attacker sends repeated login attempts to overload the authentication service. | High | Medium | P1 | Apply account and IP rate limits, bot detection, monitoring, and appropriate temporary throttling. |

| T15 | An attacker floods the certificate-signing API with requests, exhausting signing resources. | Medium | High | P1 | Apply signing-request rate limits, bounded queues, concurrency limits, and per-tenant quotas. |



### 6.6 Elevation of Privilege â€” Gaining Higher Permissions



| ID | Threat | Likelihood | Impact | Priority | Recommended Mitigation |

|---|---|---|---|---|---|

| T16 | A candidate changes their role field from candidate to employer or administrator. | Medium | Critical | P0 | Enforce roles on the server. Never allow users to assign or modify their own privileged roles. |

| T17 | An employer administrator accesses platform-level administrator functions. | Medium | High | P0 | Separate employer-admin and platform-admin roles. Apply least privilege and MFA to privileged accounts. |

| T18 | A compromised application service uses excessive permissions to request unauthorized certificate signatures. | Medium | Critical | P0 | Restrict the signing service to authorized requests, use separate service identities, and enforce least-privilege key permissions. |





## 7. OWASP ASVS 5.0.0 Compliance Mapping



The following table maps identified threats to relevant OWASP

Application Security Verification Standard (ASVS) 5.0.0 requirements.



These references provide security requirements that can be used

to guide implementation and testing.



| Threat IDs | ASVS References |

|---|---|

| T01, T14 | V6.1.1, V6.3 |

| T02 | V7.2.1, V7.2.4, V7.3.1 |

| T03, T05, T10 | V8.2.2, V8.3.1, V8.4.1 |

| T04 | V5.1.1, V5.2.2 |

| T06 | V11.6.1 |

| T07, T08, T09 | V16.2.1, V16.3.2, V16.4.2 |

| T11 | V5.3.1, V8.2.2 |

| T12 | V11.1.1, V11.1.2, V11.6.1 |

| T13 | V5.2.1, V5.2.3, V5.2.4 |

| T15 | V6.1.1, V8.3.1 |

| T16, T17 | V8.2.1, V8.3.1, V8.4.2 |

| T18 | V8.3.1, V11.1.1 |



**Important:** Mapping a threat to an ASVS requirement does not mean

the requirement has been implemented or verified. Each control must

be tested before it can be considered satisfied.



Official reference:

https://github.com/OWASP/ASVS/tree/master/5.0/en







## 8. Security Verification and Testing Plan



The following test cases define how the proposed security controls

should be verified during development and security testing.



These are planned tests. They have not been executed against a

production application.



| Test ID | Related Threat | Security Test | Expected Secure Result |

|---|---|---|---|

| ST01 | T01 | Attempt login without completing MFA. | Access to the protected account is denied. |

| ST02 | T02 | Reuse a revoked or expired session token. | Server rejects the token. |

| ST03 | T03, T05, T10 | Change the tenant ID or resume ID in an API request. | Unauthorized access is denied. |

| ST04 | T04 | Upload a file with a misleading extension or invalid file signature. | File is rejected or kept quarantined. |

| ST05 | T06 | Modify certificate data after signing. | Ed25519 signature verification fails. |

| ST06 | T07, T08, T09 | Perform a resume download, permission change, and signing request. | Audit records identify the actor, action, resource, and timestamp. |

| ST07 | T11 | Attempt to access a resume without authentication or authorization. | Resume content is not returned. |

| ST08 | T12 | Inspect application configuration, logs, and deployment secrets for private-key exposure. | Private signing key is not exposed. |

| ST09 | T13 | Upload a file exceeding the configured size limit. | Upload is rejected without exhausting resources. |

| ST10 | T14, T15 | Send repeated login and signing requests. | Rate limits prevent uncontrolled requests. |

| ST11 | T16, T17 | Attempt to change a candidate role or access platform-admin functions as an employer. | Unauthorized privilege changes and access are denied. |

| ST12 | T18 | Submit an unauthorized certificate-signing request. | Signing service rejects the request. |



### 8.1 Evidence to Collect



For each executed test, collect:



- Test date and environment.

- Test ID and related threat ID.

- Steps performed.

- Actual result.

- Expected result.

- Pass or Fail status.

- Relevant sanitized logs or screenshots.



### 8.2 Verification Status



All tests are currently marked as Planned.

A test must only be marked Passed after it has been

executed successfully and supporting evidence has been collected.





## 9. Risk Prioritization and Executive Summary



### 9.1 Critical Risks â€” P0



The following threats must be addressed before production deployment:



- T01â€“T06: Account impersonation, session replay, tenant manipulation, malicious uploads, unauthorized data modification, and certificate tampering.

- T10â€“T13: Cross-tenant data exposure, public resume access, private-key compromise, and resource exhaustion.

- T16â€“T18: Unauthorized privilege escalation and misuse of certificate-signing permissions.



### 9.2 High Risks â€” P1



The following threats require mitigation before their affected features go live:



- T08: Unauthorized administrator changes without reliable audit records.

- T09: Missing evidence of certificate-signing operations.

- T14: Authentication service abuse through repeated login attempts.

- T15: Certificate-signing service overload.



### 9.3 Moderate Risks â€” P2



- T07: Employers denying resume downloads because of insufficient audit evidence.



### 9.4 Overall Security Recommendations



1\. Enforce MFA and secure session management.

2\. Apply server-side authorization to every sensitive operation.

3\. Enforce strict tenant isolation.

4\. Validate and scan uploaded files before processing.

5\. Protect Ed25519 private keys using a secure key-management service.

6\. Maintain protected and traceable audit logs.

7\. Apply rate limits, file-size limits, and resource quotas.

8\. Execute the security verification tests before production deployment.



### 9.5 Conclusion



This STRIDE assessment identified 18 potential threats across

Spoofing, Tampering, Repudiation, Information Disclosure,

Denial of Service, and Elevation of Privilege.



The assessment prioritizes tenant isolation, authentication,

resume security, and cryptographic key protection as important

security areas.



The proposed mitigations and verification plan provide a

foundation for secure implementation and future security testing.



This document represents a design-time threat assessment,

not a completed penetration test or security certification.




