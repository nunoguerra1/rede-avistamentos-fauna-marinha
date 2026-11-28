# Etapa 5 · Módulo A — Priorização e conflitos

> Autor: Nuno Guera · Revisor: parceiro · A priorização conjunta dos dois módulos será consolidada depois.

## 1. Técnica e critérios

Técnica: **MoSCoW** (Must = essencial, Should = importante, Could = desejável). Critérios, nesta ordem:

1. **Fluxo central:** é indispensável para registrar, validar e consultar um avistamento?
2. **Dependência:** outros requisitos dependem dele?
3. **Risco:** o que acontece se ele faltar (dados incorretos, risco a pessoas ou animais, retrabalho)?
4. **Evidência:** o requisito tem origem DOC/INF ou apenas HIP?

Prioridades refletem **decisões da equipe**, não necessidades confirmadas por todos os envolvidos (DA01).

## 2. Priorização dos RF

| Requisito | Prioridade | Justificativa |
|---|---|---|
| RF-A01 | Must | Fluxo central; sem registro não há sistema |
| RF-A02 | Should | Ajuda a validar, mas o registro existe sem ele |
| RF-A03 | Should | Evidência visual melhora a validação [ACH04], porém é opcional (DEC-A06) |
| RF-A04 | Must | Local é obrigatório (RN-A04) |
| RF-A05 | Could | Beneficia operadores (ENV02), sem bloquear o fluxo; evidência INF |
| RF-A06 | Must | Evita avistamento contado como encalhe [R8]; risco ao animal se for ignorado |
| RF-A07 | Must | Identificação obrigatória (DEC-A05); sustenta RF-A09 e RF-A18 |
| RF-A08 | Should | Retorno ao observador; evidência HIP |
| RF-A09 | Should | Retorno ao observador; evidência HIP |
| RF-A10 | Must | Sem fila não há validação |
| RF-A11 | Must | Núcleo da validação (RN-A01) |
| RF-A12 | Should | Reduz rejeições por falta de dado |
| RF-A13 | Could | Qualidade, mas depende do valor de duplicidade ainda indefinido (DUV07) |
| RF-A14 | Must | Consulta é objetivo do módulo |
| RF-A15 | Could | Útil à pesquisa e ao uso com o SIMBA; não essencial na v1 |
| RF-A16 | Must | Sem validadores aprovados não há validação (RN-A02) |
| RF-A17 | Should | Moderação; evidência HIP |
| RF-A18 | Could | Indicador de perfil [RA2]; não bloqueia o fluxo |
| RF-A19 | Must | Risco à proteção de animais e áreas sensíveis (NEC-A08) |

## 3. Priorização dos RNF e das RN

| Requisito | Prioridade | Justificativa |
|---|---|---|
| RNF-A01 | Should | Tempo de registro; valor proposto |
| RNF-A02 | Must | Registro tende a ocorrer em smartphone em campo |
| RNF-A03 | Should | Público leigo |
| RNF-A04 | Should | Acessibilidade |
| RNF-A05 | Should | Desempenho da consulta |
| RNF-A06 | Should | Conexão limitada em campo |
| RNF-A07 | Should | Disponibilidade, sem criticidade de emergência |
| RNF-A08 | Must | Perda de dados em campo gera desistência e retrabalho |
| RNF-A09 | Should | Proteção da base |
| RN-A01 a RN-A03, RN-A05, RN-A07, RN-A08 | Must | Sustentam a confiabilidade do fluxo |
| RN-A04, RN-A06, RN-A09, RN-A10 | Must | Qualidade mínima e proteção de dados e localização |
| RN-A11 | Should | Apoio à eficiência da validação |