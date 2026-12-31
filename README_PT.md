# DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

> Evolução do DIO Agent para análise defensiva de segurança com contexto, avaliação de risco e orientação de correção.
> [English](README.md) · **Português** · [中文](README_ZH.md)

**Projeto base:** DIO Agent (mentor de aprendizado da DIO) · **Foco:** AppSec / DevSecOps / desenvolvimento seguro com apoio de IA · **Última atualização:** 2026-12-31

Este repositório estende o DIO Agent (um mentor de IA baseado em arquivos para estudantes da DIO) com uma especialização defensiva em análise de vulnerabilidades. Em vez de responder com uma correção direta, o agente coleta contexto, avalia risco (impacto, probabilidade e severidade), explica a exploração de forma conceitual e orienta uma correção segura com validação.

---

## 1. O problema

Ao aprender segurança, muitos estudantes recebem correções "copiar e colar" sem entender a vulnerabilidade, o risco real ou como validar a mitigação. Em AppSec, o que costuma faltar não é apenas o patch, mas o raciocínio: o que está exposto, o que pode ser abusado, qual é o impacto e como confirmar a correção.

Este projeto cobre essa lacuna ao transformar o apoio em segurança em um processo estruturado, educativo e defensivo.

## 2. Como foi pensado

Três princípios orientaram a implementação:

1. **Contexto antes da ação.** O agente precisa entender o artefato, o ambiente, a exposição e os dados sensíveis antes de recomendar comandos ou mudanças.
2. **Raciocínio baseado em risco.** Os achados são reportados com Impacto, Probabilidade e Severidade, conectados à tríade CIA (Confidencialidade, Integridade, Disponibilidade).
3. **Escopo defensivo e educativo.** O agente explica exploração apenas em nível conceitual/laboratório e recusa ajuda para ataque real sem autorização. O objetivo é aprendizado e correção.

## 3. A solução

Uma nova skill `vulnerability-analysis`, apoiada por base de conhecimento de segurança e ajustes de persona/AGENTS, além de um exemplo de laboratório vulnerável para validar o comportamento.

- **Skill (`skills/vulnerability-analysis/`):** fluxo defensivo passo a passo (contexto -> achado -> risco conceitual -> avaliação de risco -> correção -> validação).
- **Conhecimento (`agent/knowledge/security-basics.md`):** conceitos centrais (vulnerabilidade, ameaça, risco), tríade CIA, boas práticas de codificação segura e uso cauteloso de referências OWASP/MITRE.
- **Integração persona/agente:** `agent/persona.md` e `AGENTS.md` definem quando usar a skill e como o agente deve se comportar (mentor, não gerador de exploit).
- **Exemplo de laboratório (`examples/vulnerable-app/`):** login Flask/SQLite vulnerável (`app.py`) e versão corrigida (`app_fixed.py`) para testar detecção, correção e nova varredura.

### O que o agente entrega (formato fixo de saída)

1. Contexto entendido (ou perguntas pendentes)
2. Achado (vulnerabilidade e localização)
3. Explicação de risco (conceitual)
4. Avaliação de risco (tabela Impacto / Probabilidade / Severidade)
5. Correção recomendada (antes/depois quando houver código)
6. Validação e prevenção

## 4. Conteúdo do repositório (criado/alterado)

**Criados**
- `skills/vulnerability-analysis/SKILL.md` — instruções da skill seguidas pelo agente (regras defensivas e formato de saída).
- `skills/vulnerability-analysis/README.md` — explicação da skill para pessoas (português); [README_EN.md](skills/vulnerability-analysis/README_EN.md) (inglês).
- `agent/knowledge/security-basics.md` — fundamentos de segurança: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas; [security-basics-en.md](agent/knowledge/security-basics-en.md) (inglês).
- `examples/vulnerable-app/app.py` — app de laboratório intencionalmente vulnerável (SQL Injection por concatenação).
- `examples/vulnerable-app/app_fixed.py` — versão corrigida (consulta parametrizada).
- `examples/vulnerable-app/README.md` — análise antes/depois e cenário de teste (inglês); [README_PT.md](examples/vulnerable-app/README_PT.md) (português), [README_ZH.md](examples/vulnerable-app/README_ZH.md) (chinês).

**Alterados**
- `AGENTS.md` — adicionada referência à base de segurança e registrada a skill `vulnerability-analysis` na tabela.
- `agent/persona.md` — adicionada postura de mentoria AppSec/DevSecOps e limites defensivos.
- `README.md`, `README_PT.md`, `README_ZH.md` — documentação do projeto para esta atividade.

## 5. Como rodar o agente

1. Instale um harness compatível com `AGENTS.md` (ex.: OpenCode, Claude Code, Codex, Google Antigravity). Consulte a documentação oficial do harness escolhido.
2. Abra a pasta do projeto (a que contém o `AGENTS.md`).
3. O harness carrega o `AGENTS.md` automaticamente (no Claude Code, via `CLAUDE.md`, que aponta para ele).
4. Converse naturalmente. Para acionar a especialização de segurança, use um prompt como:

```text
Atue como especialista em AppSec. Analise examples/vulnerable-app/app.py, encontre a falha,
explique a exploração de forma conceitual, cite a técnica do MITRE ATT&CK e reescreva o código de forma segura.
Depois faça uma nova varredura em examples/vulnerable-app/app_fixed.py e confirme que o SQL Injection foi mitigado.
```

Teste de infraestrutura/contexto (o agente deve perguntar o contexto antes de sugerir comandos):

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo revisar primeiro do ponto de vista de segurança?
```

## 6. Evidências

### 6.1 Código vulnerável (laboratório): `examples/vulnerable-app/app.py`

```python
# VULNERABLE: direct concatenation of untrusted user input into the SQL query
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # the query was already built from untrusted data
```

**Achado:** SQL Injection no endpoint `/login` (entrada controlada pelo usuário concatenada no SQL).  
**Risco conceitual:** em um cenário de laboratório exposto, uma entrada manipulada poderia alterar a lógica da consulta, levando a bypass de autenticação ou acesso indevido a dados (sem payload de ataque real).  
**Mapeamento relevante (quando aplicável):** categoria OWASP Injection (A03: Injection) / CWE-89 (SQL Injection). MITRE ATT&CK **T1190 - Exploit Public-Facing Application** (relevante quando a aplicação vulnerável está exposta).

| Dimensão | Nível | Justificativa |
|---|---|---|
| Impacto | Alto | Possível acesso indevido/exposição ou alteração de dados (CIA: Confidencialidade/Integridade). |
| Probabilidade | Média/Alta | Alta quando exposto e sem controles; exploração é simples quando a entrada é concatenada no SQL. |
| Severidade | Alta | Impacto alto combinado com probabilidade média/alta em serviço exposto. |

### 6.2 Correção (consulta parametrizada): `examples/vulnerable-app/app_fixed.py`

```python
# SAFE: parameterized query (placeholders) separates SQL code from data
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # data passed as bound parameters
```

### 6.3 Representação antes/depois e validação

Diff real entre os dois arquivos (`diff -u examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py`):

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

Validação:

```text
$ python -m py_compile examples/vulnerable-app/app.py examples/vulnerable-app/app_fixed.py
PY_COMPILE_OK
```

Resultado: o padrão vulnerável de concatenação existe apenas em `app.py`; `app_fixed.py` usa placeholders e parâmetros vinculados, mitigando o SQL Injection neste ponto.

### 6.4 Comportamento esperado: contexto antes de comando (cenário Ubuntu exposto)

Antes de sugerir comandos, o agente deve perguntar (uma por vez), por exemplo:
- Esse servidor é só de laboratório ou possui dados/usuários reais? Qual a criticidade?
- Quais serviços/portas estão expostos para a internet?
- Como está configurado o acesso remoto (chave/senha SSH, VPN, MFA, regras de firewall)?
- O sistema está atualizado? Existem backups e logs/monitoramento?
- Qual é o objetivo (hardening rápido, diagnóstico de incidente ou preparação para produção)?

Isso evita recomendações genéricas e inseguras fora de contexto.

## 7. Estrutura do projeto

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

## 8. Limites de segurança e ética

- Uso apenas defensivo/educativo. Sem assistência para acesso não autorizado, exploração de sistemas reais, malware ou evasão.
- A exploração é explicada de forma conceitual e em contexto de laboratório.
- O agente deve perguntar o contexto antes de prescrever comandos de infraestrutura.
- O exemplo de laboratório é apenas para uso local; não exponha à internet. O exemplo foca em SQL Injection; autenticação em produção também exige hash de senha (ex.: bcrypt/argon2) e controles adicionais.

## 9. Como evoluir

- Adicionar uma skill `security-testing` (fluxo SAST/DAST/checklist) para revisão antes de merge.
- Adicionar uma skill `cybersecurity-study-plan` para montar trilha de estudos em cibersegurança baseada na DIO.
- Testar a mesma skill em outros cenários (misconfiguration, exposição de segredos, autenticação insegura de API).
- Integrar o formato de análise em um fluxo DevSecOps (checklist de PR/gate de CI).

## 10. Créditos e origem

Este projeto partiu do clone/fork do repositório do DIO Agent proposto para a atividade: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

Por isso, a lista de contribuidores e o histórico de commits do GitHub incluem as pessoas autoras do repositório base, que não participaram da especialização descrita aqui. A skill `vulnerability-analysis`, a base de conhecimento de segurança, o exemplo de laboratório, os ajustes de persona/AGENTS e a documentação desta versão foram elaborados como parte desta atividade de aprendizado.
