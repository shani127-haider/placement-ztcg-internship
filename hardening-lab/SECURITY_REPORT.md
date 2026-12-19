# Docker and Nginx Security Hardening Report

## 1. Objective

The objective of this lab was to harden a containerized Node.js application and its Nginx reverse proxy by applying Docker security practices and HTTP security controls.

## 2. Dockerfile Hardening

The Dockerfile was improved with the following controls:

- Multi-stage Docker build to separate build and runtime stages.
- Dedicated non-root user (`appuser`) to reduce container privileges.
- Health check to monitor application availability.
- Production runtime stage containing only the required application files.
- Node.js Alpine image to keep the runtime image lightweight.

## 3. Nginx Security Hardening

The following security controls were implemented:

- Disabled Nginx version disclosure using `server_tokens off`.
- Blocked hidden files using `location ~ /\. { deny all; }`.
- Enforced TLS 1.2 and TLS 1.3.
- Configured HTTP-to-HTTPS redirection.
- Enabled HTTP Strict Transport Security (HSTS).
- Added Content Security Policy (CSP).
- Added X-Frame-Options: DENY.
- Added X-Content-Type-Options: nosniff.
- Configured authentication rate limiting.
- Configured HTTP 429 responses for excessive requests.

## 4. Security Testing Results

| Test | Expected Result | Result |
|---|---|---|
| Nginx configuration validation | Successful | Passed |
| Docker application health check | Healthy | Passed |
| Non-root container user | appuser | Passed |
| HTTP redirection | 301 | Passed |
| Hidden file protection | 403 | Passed |
| Security headers | Present | Passed |
| Authentication rate limiting | Excess requests rejected | Passed |
| Rate-limit response | 429 | Passed |

## 5. Vulnerabilities and Risks Addressed

1. Excessive container privileges: reduced through a dedicated non-root user.
2. Unnecessary runtime build tools: excluded from the final runtime stage.
3. Application availability monitoring: addressed through Docker HEALTHCHECK.
4. Server version disclosure: reduced through server_tokens off.
5. Unauthorized access to hidden files: blocked by Nginx.
6. Unencrypted HTTP communication: redirected to HTTPS.
7. Weak TLS configuration: restricted to TLS 1.2 and TLS 1.3.
8. Clickjacking: mitigated through X-Frame-Options.
9. MIME-sniffing attacks: mitigated through X-Content-Type-Options.
10. Content injection risks: reduced through Content Security Policy.
11. Excessive authentication requests: mitigated through rate limiting.

## 6. Important Notes

- The TLS certificate used in this lab is self-signed and intended only for local testing.
- The login endpoint is a demonstration endpoint and does not implement real authentication.
- Production deployment requires a trusted TLS certificate, suitable secrets management, and additional application-level security controls.

## 7. Conclusion

The Docker and Nginx hardening lab successfully demonstrated container security, secure HTTPS configuration, security headers, hidden-file protection, and authentication rate limiting.