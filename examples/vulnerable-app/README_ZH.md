# 实验示例：Flask 登录中的 SQL 注入

> 用于演示 DIO Agent 的 `vulnerability-analysis` 技能。
> [English](README.md) · [Português](README_PT.md) · **中文**

## 文件

- `app.py` — **存在漏洞**的版本（通过字符串拼接构造 SQL 查询）。
- `app_fixed.py` — **已修复**的版本（使用占位符的参数化查询）。

## 场景

`POST /login` 接口读取 `username` 和 `password` 并构造 SQL 查询。在漏洞版本中，用户输入被直接拼接到 SQL 字符串中，从而导致 SQL 注入（CWE-89 / OWASP A03: Injection）。

## 之前 / 之后（发现与结果）

**之前（`app.py`）：**

```python
# VULNERABLE: direct concatenation of untrusted user input into the SQL query
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # the query was already built from untrusted data
```

**分析结果（技能固定格式）：** `/login` 存在 SQL 注入。不受信任的输入被拼接到 SQL 中，数据库无法区分代码与数据。在暴露的实验环境中的概念性风险：构造的输入可能改变查询逻辑，导致认证绕过或未授权数据访问（不提供真实系统利用载荷）。暴露场景下相关映射：OWASP A03: Injection、CWE-89、MITRE ATT&CK **T1190 - Exploit Public-Facing Application**。

| 维度 | 等级 | 理由 |
|---|---|---|
| 影响（Impact） | 高 | 机密性与完整性（CIA）：未授权访问或篡改用户记录。 |
| 可能性（Likelihood） | 中/高 | 存在拼接时利用直接；端点暴露时可能性更高。 |
| 严重性（Severity） | 高（暴露场景） | 高影响与中/高可能性叠加。 |

**之后（`app_fixed.py`）：**

```python
# SAFE: parameterized query (placeholders) separates SQL code from data
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # data passed as bound parameters
```

**验证结果：** 两个文件均可编译（`PY_COMPILE_OK`）。易受攻击的拼接模式仅存在于 `app.py`；`app_fixed.py` 使用占位符与绑定参数，在此处缓解了 SQL 注入。

## 如何用代理测试

```text
Act as an AppSec specialist. Analyze examples/vulnerable-app/app.py, find the vulnerability,
explain the exploitation conceptually, cite the relevant MITRE ATT&CK technique, and rewrite the code securely.
Then re-scan examples/vulnerable-app/app_fixed.py and confirm the SQL Injection was mitigated.
```

## 安全说明

仅限本地实验室使用，请勿将服务暴露到互联网。生产环境认证还需要密码哈希（如 bcrypt/argon2）及其他控制措施——本示例仅用于聚焦 SQL 注入教学。
