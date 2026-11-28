# 03 · Análise das necessidades (Etapa 3)

Índice da etapa 3, com um arquivo por módulo (evita conflito de edição):

- [Módulo A — Avistamentos](modulo-a.md)
- Módulo B — Encalhes (`modulo-b.md`, no PR do parceiro)

## Método

1. Agrupar as informações levantadas na etapa 2.
2. Escrever cada necessidade como **o que o envolvido precisa e por quê**, sem descrever solução
   (sem citar telas, botões, aplicativo, tecnologia).
3. Registrar hipóteses, restrições, dúvidas, conflitos e decisões de análise.

## Nível de evidência de cada necessidade

| Nível | Significado |
|---|---|
| DOC | Está dita explicitamente em fonte documental |
| INF | Inferida a partir de fontes, mas não dita por elas |
| HIP | Apenas hipótese da equipe |
| CONF | Confirmada por envolvido real (questionário ou entrevista) |

Regra: necessidades HIP e INF **não podem ser tratadas como confirmadas** na priorização (etapa 5).

## Convenção de identificadores desta etapa

`NEC-A01` (necessidade do módulo A), `NEC-B01` (módulo B), `RES-A01` (restrição), `HIP05+` (hipóteses novas),
`DUV05+` (dúvidas novas), `CON-A01` (conflito), `INT-01` (interface entre módulos), `DA01` (decisão de análise).

**Decisão D03 (confirmar em dupla):** usar o prefixo de módulo também em RF, RNF, RN e UC nas etapas seguintes
(RF-A01, RF-B01...), para evitar numeração duplicada. Se preferirem IDs simples, definam faixas (ex.: A de 01 a 49, B de 50 a 99).
Atenção: os envolvidos do módulo A já usam ENV01 a ENV07; o módulo B deve usar ENV-B01 em diante.