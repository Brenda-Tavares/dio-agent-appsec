# Exemplo de laboratório: SQL Injection em login Flask

> Artefato de demonstração para a skill `vulnerability-analysis` do DIO Agent.
> [English](README.md) · **Português** · [中文](README_ZH.md)

## Arquivos

- `app.py` — versão **vulnerável** (SQL montado por concatenação de entrada do usuário).
- `app_fixed.py` — versão **corrigida** (consulta parametrizada com placeholders).

## Cenário

O endpoint `POST /login` recebe `username` e `password` e monta uma query SQL. Na versão vulnerável, a entrada do usuário é concatenada diretamente na string SQL, permitindo SQL Injection (CWE-89 / OWASP A03: Injection).

## Antes / depois (o achado e o resultado)

**Antes (`app.py`):**

```python
# VULNERÁVEL: concatenação direta de entrada do usuário na query SQL
query = (
    "SELECT id, username FROM users "
    "WHERE username = '" + username + "' AND password = '" + password + "'"
)
...
cur.execute(query)  # a query já foi montada com dados não confiáveis
```

**Resultado da análise (formato da skill):** SQL Injection em `/login`. Entrada não confiável é concatenada ao SQL, impedindo que o banco distinga código de dado. Risco conceitual em laboratório exposto: entrada manipulada pode alterar a lógica da consulta, levando a bypass de autenticação ou acesso indevido a dados (sem payload de ataque real). Mapeamento relevante quando exposto: OWASP A03: Injection, CWE-89, MITRE ATT&CK **T1190 - Exploit Public-Facing Application**.

| Dimensão | Nível | Justificativa |
|---|---|---|
| Impacto | Alto | Confidencialidade e Integridade (CIA): acesso ou alteração indevida de registros. |
| Probabilidade | Média/Alta | Exploração direta quando há concatenação; maior se o endpoint estiver exposto. |
| Severidade | Alta (exposto) | Impacto alto somado a probabilidade média/alta. |

**Depois (`app_fixed.py`):**

```python
# SEGURO: consulta parametrizada (placeholders) separa código SQL de dados
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
...
cur.execute(query, (username, password))  # dados passam como parâmetros vinculados
```

**Resultado da validação:** ambos os arquivos compilam (`PY_COMPILE_OK`). O padrão vulnerável de concatenação existe apenas em `app.py`; `app_fixed.py` usa placeholders e parâmetros vinculados, mitigando o SQL Injection neste ponto.

## Como testar com o agente

```text
Atue como especialista em AppSec. Analise examples/vulnerable-app/app.py, encontre a falha,
explique a exploração de forma conceitual, cite a técnica do MITRE ATT&CK e reescreva o código de forma segura.
Depois faça uma nova varredura em examples/vulnerable-app/app_fixed.py e confirme que o SQL Injection foi mitigado.
```

## Observação de segurança

Código apenas para laboratório local; não exponha o serviço à internet. Autenticação em produção também exige hash de senha (ex.: bcrypt/argon2) e controles adicionais — este exemplo isola o SQL Injection para fins didáticos.
