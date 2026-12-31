# Segurança de software: bases para análise

Este arquivo dá ao DIO Agent o vocabulário mínimo para conduzir análises de vulnerabilidade com clareza. Use quando a conversa envolver falhas, risco, hardening ou correção segura.

## Conceitos essenciais

- **Vulnerabilidade:** uma fraqueza no código, configuração, processo ou arquitetura que pode ser explorada. Ex.: consulta SQL montada por concatenação, senha padrão, porta de administração exposta.
- **Ameaça:** algo ou alguém capaz de explorar a vulnerabilidade (ou um evento acidental que cause dano). Ex.: atacante na internet, malware, insider mal-intencionado, erro humano.
- **Risco:** a combinação da **probabilidade** de a ameaça explorar a vulnerabilidade com o **impacto** se isso acontecer. Risco não é a falha em si; é a falha no contexto.

> Regra prática: vulnerabilidade é a porta destrancada; ameaça é quem pode tentar abrir; risco depende de a porta dar para a rua ou para um armário vazio.

## Tríade CIA (Confidencialidade, Integridade, Disponibilidade)

- **Confidencialidade:** só quem tem autorização acessa a informação. Violação típica: vazamento de dados, credenciais expostas.
- **Integridade:** a informação/sistema não é alterado de forma indevida. Violação típica: alteração de registros, injeção de código/comandos.
- **Disponibilidade:** o sistema/dado está acessível quando necessário. Violação típica: queda de serviço, DoS, ransomware.

Ao avaliar impacto, diga qual pilar da CIA é afetado.

## Como avaliar risco (linguagem simples)

| Dimensão | Perguntas que ajudam |
|----------|----------------------|
| **Impacto** | O que acontece se explorarem? Que dado/sistema é afetado? Há dano financeiro, legal, reputacional, operacional? Qual pilar CIA? |
| **Probabilidade** | O ativo está exposto? Precisa de autenticação? A exploração é simples? Existe controle que dificulta? Há exploit conhecido? |
| **Severidade** | Combinação de impacto e probabilidade. Alto impacto + probabilidade média/alta = severidade alta/crítica. |

Níveis sugeridos: **Baixo / Médio / Alto** (pode usar Crítico quando impacto e probabilidade forem altos e o ativo for sensível).

## Boas práticas de defesa (gerais)

- **Valide e trate entrada:** nunca confie em dado do usuário, arquivo, rede ou API externa.
- **Consultas parametrizadas / prepared statements:** evite concatenar SQL.
- **Princípio do menor privilégio:** usuários, serviços e tokens só com as permissões mínimas.
- **Segredos fora do código:** use variáveis de ambiente/secret manager; nunca commitar credenciais.
- **Escape/encoding de saída:** previne XSS ao renderizar dados.
- **Autenticação e autorização corretas:** verifique identidade e permissão em cada ação sensível.
- **Atualizações e configuração segura:** patches, TLS, desabilitar serviços desnecessários, firewall.
- **Registro e monitoramento:** logs úteis para detectar e investigar incidentes (sem vazar segredos).
- **Defesa em profundidade:** mais de um controle; não dependa de uma única barreira.

## Referências de classificação (use com cuidado)

- **OWASP Top 10:** lista de riscos comuns em aplicações web (ex.: Injection, Broken Access Control). Útil para nomear categoria.
- **MITRE ATT&CK:** base de conhecimento de táticas/técnicas de ataque observadas. Útil para contextualizar comportamento de ameaça (ex.: `T1190 - Exploit Public-Facing Application` para exploração de app exposto). Cite só quando for pertinente e você tiver confiança.

## Limites

- Este arquivo é base educativa, não checklist exaustivo nem política de compliance.
- Não use para orientar ataque a sistemas reais. Análise aqui é defensiva e em contexto autorizado/laboratório.
- Quando o cenário for infraestrutura (ex.: servidor exposto), considere exposição de rede, autenticação, patching, backups e monitoramento antes de sugerir comandos.