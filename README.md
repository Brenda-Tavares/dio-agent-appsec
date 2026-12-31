# DIO Agent — AppSec Vulnerability Analysis Specialization

> An evolution of the DIO Agent that performs defensive security analysis with context, risk assessment, and guided remediation.
> **English** · [Português](README_PT.md) · [中文](README_ZH.md)

**Base project:** DIO Agent (DIO learning mentor) · **Focus:** AppSec / DevSecOps / AI-assisted secure development · **Last update:** 2026-12-31

This repository extends the DIO Agent (a file-based AI mentor for DIO students) with a defensive vulnerability-analysis specialization. Instead of returning a direct fix, the agent gathers context, evaluates risk (impact, likelihood, severity), explains exploitation conceptually, and guides a safe remediation with validation.

---

## 1. The problem

Students learning security often receive "copy-paste" fixes without understanding the vulnerability, the real risk, or how to validate the correction. For AppSec work, the missing step is usually not the patch itself, but the reasoning: what is exposed, what can be abused, what is the impact, and how to confirm the mitigation.

This project addresses that gap by turning security help into a structured, educational, defensive process.

## 2. How it was approached

Three principles guided the implementation:

1. **Context before action.** The agent must understand the artifact, environment, exposure, and sensitive data before recommending commands or changes.
2. **Risk-based reasoning.** Findings are reported with Impact, Likelihood, and Severity, tied to the CIA triad (Confidentiality, Integrity, Availability).
3. **Defensive and educational scope.** The agent explains exploitation only at a conceptual/lab level and refuses real-world unauthorized attack assistance. The goal is learning and remediation.

## 3. The solution

A new `vulnerability-analysis` skill, backed by a security knowledge base and persona/agent rules, plus a vulnerable lab example to validate behavior.

- **Skill (`skills/vulnerability-analysis/`):** a step-by-step defensive workflow (context -> finding -> conceptual risk -> risk rating -> remediation -> validation).
- **Knowledge (`agent/knowledge/security-basics.md`):** core concepts (vulnerability, threat, risk), CIA triad, secure-coding practices, and cautious use of OWASP/MITRE references.
- **Persona/agent integration:** `agent/persona.md` and `AGENTS.md` instruct the agent when to use the skill and how to behave (mentor, not exploit generator).
- **Lab example (`examples/vulnerable-app/`):** a vulnerable Flask/SQLite login (`app.py`) and a fixed version (`app_fixed.py`) to test detection, correction, and re-scan.

### What the agent produces (fixed output format)

1. Context understood (or pending questions)
2. Finding (vulnerability and location)
3. Conceptual risk explanation
4. Risk assessment (Impact / Likelihood / Severity table)
5. Recommended remediation (before/after when code is available)
6. Validation and prevention steps

## 4. Repository contents (created/changed)

**Created**
- `skills/vulnerability-analysis/SKILL.md` — skill instructions followed by the agent (defensive rules and output format).
- `skills/vulnerability-analysis/README.md` — human-readable explanation of the skill (Portuguese); [README_EN.md](skills/vulnerability-analysis/README_EN.md) (English).
- `agent/knowledge/security-basics.md` — security fundamentals: vulnerability, threat, risk, CIA triad, best practices; [security-basics-en.md](agent/knowledge/security-basics-en.md) (English).
- `examples/vulnerable-app/app.py` — intentionally vulnerable lab app (SQL Injection via string concatenation).
- `examples/vulnerable-app/app_fixed.py` — fixed version (parameterized query).
- `examples/vulnerable-app/README.md` — before/after analysis and test scenario (English); [README_PT.md](examples/vulnerable-app/README_PT.md) (Portuguese), [README_ZH.md](examples/vulnerable-app/README_ZH.md) (Chinese).

**Changed**
- `AGENTS.md` — added security knowledge reference and registered the `vulnerability-analysis` skill in the skills table.
- `agent/persona.md` — added AppSec/DevSecOps mentoring posture and defensive limits.
- `README.md`, `README_PT.md`, `README_ZH.md` — project documentation for this activity.

## 5. How to run the agent

1. Install a harness that supports `AGENTS.md` (e.g., OpenCode, Claude Code, Codex, Google Antigravity). See the official docs for the chosen harness.
2. Open the project folder (the one containing `AGENTS.md`).
3. The harness loads `AGENTS.md` automatically (Claude Code uses `CLAUDE.md`, which points to it).
4. Chat naturally. To trigger the security specialization, use a prompt like:

```text
Act as an AppSec specialist. Analyze examples/vulnerable-app/app.py, find the vulnerability,
explain the exploitation conceptually, cite the relevant MITRE ATT&CK technique, and rewrite the code securely.
Then re-scan examples/vulnerable-app/app_fixed.py and confirm the SQL Injection was mitigated.
```

Infrastructure/context test (the agent should ask context questions before suggesting commands):

```text
I have an Ubuntu lab server exposed to the internet. What should I review first from a security perspective?
```

## 6. Evidence

### 6.1 Vulnerable code (lab): `examples/vulnerable-app/app.py`

```python
# VULNERABLE: direct concatenation of user input into SQL query
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # query was built with untrusted data
```

**Finding:** SQL Injection in `/login` (user-controlled input concatenated into SQL).  
**Conceptual risk:** in an exposed lab scenario, manipulated input could alter query logic, leading to authentication bypass or unauthorized data access (no real-world exploit payload provided).  
**Relevant mapping (when applicable):** OWASP Injection category (A03: Injection) / CWE-89 (SQL Injection). MITRE ATT&CK **T1190 - Exploit Public-Facing Application** (relevant when the vulnerable app is exposed).

| Dimension | Level | Rationale |
|---|---|---|
| Impact | High | Potential unauthorized access/data exposure or data manipulation (CIA: Confidentiality/Integrity). |
| Likelihood | Medium/High | High when exposed and no controls; exploitation is straightforward when input is concatenated into SQL. |
| Severity | High | High impact combined with medium/high likelihood in an exposed service. |

### 6.2 Fix (parameterized query): `examples/vulnerable-app/app_fixed.py`

```python
# SAFE: parameterized query separates SQL code from data
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # data passed as parameters
```

### 6.3 Before / after representation and validation

Unified diff between the two code files (`diff -u examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py`):

```diff
-    # VULNERABLE: direct concatenation of untrusted user input into the SQL query
-    query = (
-        "SELECT id, username FROM users "
-        "WHERE username = '" + username + "' AND password = '" + password + "'"
-    )
+    # SAFE: parameterized query (placeholders) separates SQL code from data
+    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
 
     conn = get_db()
     cur = conn.cursor()
-    cur.execute(query)  # the query was already built from untrusted data
+    cur.execute(query, (username, password))  # data passed as bound parameters
```

Validation command and result:

```text
$ python -m py_compile examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py
PY_COMPILE_OK
```

Result: the vulnerable concatenation pattern exists only in `app.py`; `app_fixed.py` uses placeholders and bound parameters, mitigating SQL Injection at this point.

### 6.4 Expected context-first behavior (Ubuntu lab server scenario)

Before suggesting commands, the agent should ask (one at a time), for example:
- Is this server lab-only or does it hold real data/users? What is the criticality?
- Which services/ports are exposed to the internet?
- How is remote access configured (SSH keys/password, VPN, MFA, firewall rules)?
- Is the system patched? Are there backups and logs/monitoring?
- What is the goal (quick hardening checklist, incident diagnosis, or production preparation)?

This prevents unsafe, generic command recommendations outside context.

## 7. Project structure

```text
.
├── README.md
├── README_PT.md
├── README_ZH.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       ├── security-basics.md
│       └── security-basics-en.md
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md
│   │   ├── README.md
│   │   └── README_EN.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
├── examples/
│   └── vulnerable-app/
│       ├── app.py
│       ├── app_fixed.py
│       ├── README.md
│       ├── README_PT.md
│       └── README_ZH.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

## 8. Security and ethical limits

- Defensive/educational use only. No assistance for unauthorized access, exploitation of real systems, malware, or evasion.
- Exploitation is explained conceptually and in lab context.
- The agent must ask for context before prescribing infrastructure commands.
- The lab example is for local use only; do not expose it to the internet. The example focuses on SQL Injection; production authentication also requires password hashing (e.g., bcrypt/argon2) and additional controls.

## 9. How to evolve next

- Add a `security-testing` skill (SAST/DAST/checklist workflow) for pre-merge review.
- Add a `cybersecurity-study-plan` skill that builds a DIO-based learning path.
- Test the same skill against other scenarios (misconfiguration, secrets exposure, insecure API auth).
- Integrate the analysis format into a DevSecOps review flow (PR checklist/CI gate).

## 10. Credits and origin

This project started as a clone/fork of the DIO Agent repository proposed for the activity: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

The GitHub contributor list and commit history therefore include the authors of the base repository, who did not take part in the specialization described here. The `vulnerability-analysis` skill, the security knowledge base, the lab example, the persona/AGENTS updates and the documentation of this version were authored as part of this learning activity.
