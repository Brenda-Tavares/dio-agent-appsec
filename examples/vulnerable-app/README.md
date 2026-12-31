# Lab example: SQL Injection in a Flask login

> Demonstration artifact for the `vulnerability-analysis` skill of the DIO Agent.
> **English** · [Português](README_PT.md) · [中文](README_ZH.md)

## Files

- `app.py` — **vulnerable** version (SQL query built by string concatenation of user input).
- `app_fixed.py` — **fixed** version (parameterized query with placeholders).

## Scenario

The `POST /login` endpoint reads `username` and `password` and builds a SQL query. In the vulnerable version, user input is concatenated directly into the SQL string, allowing SQL Injection (CWE-89 / OWASP A03: Injection).

## Before / after (the finding and the result)

**Before (`app.py`):**

```python
# VULNERABLE: direct concatenation of untrusted user input into the SQL query
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # the query was already built from untrusted data
```

**Analysis result (skill format):** SQL Injection in `/login`. Untrusted input is concatenated into SQL, so the database cannot distinguish code from data. Conceptual risk in an exposed lab: manipulated input can change the query logic, leading to authentication bypass or unauthorized data access (no real-world exploit payload provided). Relevant mapping when exposed: OWASP A03: Injection, CWE-89, MITRE ATT&CK **T1190 - Exploit Public-Facing Application**.

| Dimension | Level | Rationale |
|---|---|---|
| Impact | High | Confidentiality and Integrity (CIA): unauthorized access or modification of user records. |
| Likelihood | Medium/High | Straightforward to exploit when input is concatenated; higher when the endpoint is exposed. |
| Severity | High (exposed) | High impact combined with medium/high likelihood. |

**After (`app_fixed.py`):**

```python
# SAFE: parameterized query (placeholders) separates SQL code from data
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # data passed as bound parameters
```

**Validation result:** both files compile (`PY_COMPILE_OK`). The vulnerable concatenation pattern is present only in `app.py`; `app_fixed.py` uses placeholders and bound parameters, mitigating SQL Injection at this point.

## How to test with the agent

```text
Act as an AppSec specialist. Analyze examples/vulnerable-app/app.py, find the vulnerability,
explain the exploitation conceptually, cite the relevant MITRE ATT&CK technique, and rewrite the code securely.
Then re-scan examples/vulnerable-app/app_fixed.py and confirm the SQL Injection was mitigated.
```

## Security note

Local lab code only; do not expose this service to the internet. Production authentication also requires password hashing (e.g., bcrypt/argon2) and additional controls — this example isolates SQL Injection for teaching purposes.
