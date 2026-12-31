# Security fundamentals for software analysis

> English version of [security-basics.md](security-basics.md). Base knowledge for the DIO Agent when conducting defensive vulnerability analysis.

## Core concepts

- **Vulnerability:** a weakness in code, configuration, process, or architecture that can be exploited. Example: SQL query built by string concatenation, default password, exposed admin port.
- **Threat:** something or someone capable of exploiting the vulnerability (or an accidental event that causes harm). Example: attacker on the internet, malware, malicious insider, human error.
- **Risk:** the combination of the **likelihood** that a threat exploits the vulnerability and the **impact** if it happens. Risk is not the flaw alone; it is the flaw in context.

> Practical rule: the vulnerability is the unlocked door; the threat is who can try to open it; the risk depends on whether the door faces the street or an empty closet.

## The CIA triad (Confidentiality, Integrity, Availability)

- **Confidentiality:** only authorized parties access information. Typical violation: data leak, exposed credentials.
- **Integrity:** information and systems are not altered without authorization. Typical violation: altered records, code/command injection.
- **Availability:** the system/data is accessible when needed. Typical violation: service outage, DoS, ransomware.

When assessing impact, state which CIA pillar is affected.

## How to assess risk (plain language)

| Dimension | Guiding questions |
|---|---|
| **Impact** | What happens if it is exploited? Which data/system is affected? Is there financial, legal, reputational, or operational harm? Which CIA pillar? |
| **Likelihood** | Is the asset exposed? Is authentication required? Is exploitation simple? Are there controls that make it harder? Is a known exploit available? |
| **Severity** | Combination of impact and likelihood. High impact + medium/high likelihood = high/critical severity. |

Suggested levels: **Low / Medium / High** (add **Critical** when both impact and likelihood are high and the asset is sensitive).

## Defensive best practices (general)

- **Validate and handle input:** never trust data from users, files, networks, or external APIs.
- **Parameterized queries / prepared statements:** never concatenate SQL.
- **Least privilege:** users, services, and tokens get only the permissions they need.
- **Secrets out of code:** use environment variables or a secret manager; never commit credentials.
- **Output encoding/escaping:** prevents XSS when rendering data.
- **Correct authentication and authorization:** verify identity and permission on every sensitive action.
- **Patching and secure configuration:** updates, TLS, disable unnecessary services, firewall.
- **Logging and monitoring:** useful records for detection and investigation, without leaking secrets.
- **Defense in depth:** multiple layers of control; never rely on a single barrier.

## Classification references (use carefully)

- **OWASP Top 10:** common web application risks (e.g., Injection, Broken Access Control). Useful for naming a category.
- **MITRE ATT&CK:** knowledge base of observed adversary tactics and techniques (e.g., `T1190 - Exploit Public-Facing Application` for exploiting an exposed app). Cite only when relevant and when confident.

## Limits

- This file is educational foundation material, not an exhaustive checklist or compliance policy.
- Do not use it to guide attacks on real systems. Analysis here is defensive and limited to authorized/lab contexts.
- For infrastructure scenarios (e.g., an exposed server), consider network exposure, authentication, patching, backups, and monitoring before suggesting commands.
