# DIO Agent — 漏洞分析（AppSec）专项能力

> 将 DIO Agent 演进为具备防御性安全分析能力的代理：先理解上下文，再评估风险，并给出可验证的修复建议。
> [English](README.md) · [Português](README_PT.md) · **中文**

**基础项目：** DIO Agent（DIO 学习导师代理） · **重点方向：** AppSec / DevSecOps / AI 辅助的安全开发 · **最后更新：** 2026-12-31

本仓库在 DIO Agent（面向 DIO 学习者的文件化 AI 导师）的基础上，增加了防御性的漏洞分析专项能力。代理不会直接给出“照抄即可”的答案，而是先收集上下文，评估风险（影响、可能性、严重性），以概念化方式解释利用原理，并给出可验证的安全修复方案。

---

## 1. 问题

在学习安全时，很多学生只拿到“复制粘贴”的修复方案，却不理解漏洞本身、真实风险以及如何验证修复是否生效。在 AppSec 场景中，缺失的往往不是补丁，而是推理过程：暴露面在哪里、可能被如何滥用、影响是什么、如何确认缓解有效。

本项目通过将安全帮助转化为结构化、可教学、以防御为导向的流程来解决这一问题。

## 2. 设计思路

实现遵循三个原则：

1. **先理解上下文，再行动。** 在建议命令或修改之前，代理必须了解工件、运行环境、暴露面和敏感数据。
2. **基于风险的推理。** 发现的问题使用影响（Impact）、可能性（Likelihood）、严重性（Severity）进行报告，并关联 CIA 三要素（机密性、完整性、可用性）。
3. **防御性与教学性范围。** 代理仅在概念/实验室层面解释利用方式，拒绝协助对真实系统的未授权攻击。目标是学习与修复。

## 3. 解决方案

新增 `vulnerability-analysis` 技能，并配套安全知识库、persona/AGENTS 规则，以及用于验证行为的漏洞实验示例。

- **技能（`skills/vulnerability-analysis/`）：** 防御性分步流程（上下文 -> 发现 -> 概念性风险 -> 风险评估 -> 修复 -> 验证）。
- **知识库（`agent/knowledge/security-basics.md`）：** 核心概念（漏洞、威胁、风险）、CIA 三要素、安全编码实践，以及对 OWASP/MITRE 参考的谨慎使用。
- **Persona/Agent 集成：** `agent/persona.md` 与 `AGENTS.md` 定义了何时使用该技能以及代理应如何行为（导师，而非漏洞利用生成器）。
- **实验示例（`examples/vulnerable-app/`）：** 存在漏洞的 Flask/SQLite 登录示例（`app.py`）及修复版本（`app_fixed.py`），用于测试发现、修复与复查。

### 代理输出（固定格式）

1. 已理解的上下文（或待确认问题）
2. 发现的问题（漏洞及位置）
3. 概念性风险说明
4. 风险评估（影响 / 可能性 / 严重性 表格）
5. 修复建议（有代码时提供前后对比）
6. 验证与预防措施

## 4. 仓库内容（新增/修改）

**新增**
- `skills/vulnerability-analysis/SKILL.md` — 代理遵循的技能说明（防御规则与输出格式）。
- `skills/vulnerability-analysis/README.md` — 面向人类读者的技能说明（葡萄牙语）；[README_EN.md](skills/vulnerability-analysis/README_EN.md)（英语）。
- `agent/knowledge/security-basics.md` — 安全基础：漏洞、威胁、风险、CIA 三要素与最佳实践；[security-basics-en.md](agent/knowledge/security-basics-en.md)（英语）。
- `examples/vulnerable-app/app.py` — 故意包含漏洞的实验应用（通过字符串拼接导致 SQL 注入）。
- `examples/vulnerable-app/app_fixed.py` — 修复版本（参数化查询）。
- `examples/vulnerable-app/README.md` — 前后分析与测试场景（英语）；[README_PT.md](examples/vulnerable-app/README_PT.md)（葡萄牙语），[README_ZH.md](examples/vulnerable-app/README_ZH.md)（中文）。

**修改**
- `AGENTS.md` — 增加安全知识库引用，并在技能表中注册 `vulnerability-analysis`。
- `agent/persona.md` — 增加 AppSec/DevSecOps 导师姿态与防御性限制。
- `README.md`, `README_PT.md`, `README_ZH.md` — 本次活动的项目文档。

## 5. 如何运行代理

1. 安装支持 `AGENTS.md` 的 harness（例如 OpenCode、Claude Code、Codex、Google Antigravity）。请参考所选工具的官方文档。
2. 打开本项目文件夹（包含 `AGENTS.md` 的目录）。
3. harness 会自动加载 `AGENTS.md`（Claude Code 通过 `CLAUDE.md` 指向该文件）。
4. 以自然语言对话。要触发安全专项能力，可使用如下提示：

```text
Act as an AppSec specialist. Analyze examples/vulnerable-app/app.py, find the vulnerability,
explain the exploitation conceptually, cite the relevant MITRE ATT&CK technique, and rewrite the code securely.
Then re-scan examples/vulnerable-app/app_fixed.py and confirm the SQL Injection was mitigated.
```

基础设施/上下文测试（代理应在建议命令前先询问上下文）：

```text
I have an Ubuntu lab server exposed to the internet. What should I review first from a security perspective?
```

## 6. 证据

### 6.1 漏洞代码（实验室）：`examples/vulnerable-app/app.py`

```python
# VULNERABLE: direct concatenation of untrusted user input into the SQL query
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # the query was already built from untrusted data
```

**发现：** `/login` 存在 SQL 注入（用户可控输入被拼接进 SQL）。  
**概念性风险：** 在暴露的实验场景中，恶意构造的输入可能改变查询逻辑，导致认证绕过或未授权数据访问（不提供面向真实系统的利用载荷）。  
**相关映射（在适用时）：** OWASP Injection 类别（A03: Injection）/ CWE-89（SQL Injection）。MITRE ATT&CK **T1190 - Exploit Public-Facing Application**（当存在漏洞的应用暴露在外时适用）。

| 维度 | 等级 | 理由 |
|---|---|---|
| 影响（Impact） | 高 | 可能导致未授权访问/数据泄露或数据篡改（CIA：机密性/完整性）。 |
| 可能性（Likelihood） | 中/高 | 若服务暴露且缺少控制措施则较高；当输入被拼接进 SQL 时利用较为直接。 |
| 严重性（Severity） | 高 | 在暴露服务中，高影响与中/高可能性叠加。 |

### 6.2 修复（参数化查询）：`examples/vulnerable-app/app_fixed.py`

```python
# SAFE: parameterized query (placeholders) separates SQL code from data
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # data passed as bound parameters
```

### 6.3 前后对比与验证

两个文件之间的真实差异（`diff -u examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py`）：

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

验证命令与结果：

```text
$ python -m py_compile examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py
PY_COMPILE_OK
```

结论：易受攻击的拼接模式仅存在于 `app.py`；`app_fixed.py` 使用占位符与绑定参数，在此处缓解了 SQL 注入。

### 6.4 预期的“先问上下文”行为（Ubuntu 实验服务器暴露场景）

在建议命令之前，代理应逐条询问，例如：
- 该服务器仅用于实验室，还是承载真实数据/用户？关键性如何？
- 哪些服务/端口暴露在互联网？
- 远程访问如何配置（SSH 密钥/密码、VPN、MFA、防火墙规则）？
- 系统是否已打补丁？是否有备份与日志/监控？
- 目标是什么（快速加固清单、事件排查，还是生产准备）？

这样可以避免在缺乏上下文时给出不安全、过于泛化的命令建议。

## 7. 项目结构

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

## 8. 安全与伦理边界

- 仅限防御/教学用途。不协助未授权访问、真实系统利用、恶意软件或规避检测。
- 仅在概念层面和实验室上下文中解释利用方式。
- 在给出基础设施命令前，代理必须先询问上下文。
- 实验示例仅限本地使用，请勿暴露到互联网。该示例聚焦 SQL 注入；生产环境中的认证还需要密码哈希（如 bcrypt/argon2）及其他控制措施。

## 9. 后续演进方向

- 新增 `security-testing` 技能（SAST/DAST/检查清单流程），用于合并前审查。
- 新增 `cybersecurity-study-plan` 技能，基于 DIO 内容生成网络安全学习路径。
- 在更多场景中测试同一技能（错误配置、密钥泄露、不安全的 API 认证）。
- 将该分析格式接入 DevSecOps 流程（PR 检查清单/CI 门禁）。

## 10. 致谢与来源

本项目基于本次活动提供的 DIO Agent 仓库克隆/派生而来：[digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)。

因此，GitHub 上的贡献者列表与提交历史包含基础仓库的作者，他们并未参与此处所述的专项演进。本派生版本中的 `vulnerability-analysis` 技能、安全知识库、实验室示例、persona/AGENTS 调整以及文档均为本次学习活动所完成。
