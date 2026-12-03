# Etapa 7 · Módulo A — Rastreabilidade

> Autor: Nuno Guera · Revisor: parceiro · Status: rascunho em revisão

## 1. Matriz: necessidade, requisitos e casos de uso

| Necessidade | Requisitos funcionais | RNF | Regras | Casos de uso | Situação da revisão |
|---|---|---|---|---|---|
| NEC-A01 | RF-A01 | RNF-A03, A04 | — | UC-A01 | Pendente |
| NEC-A02 | RF-A01, A04 | RNF-A01, A02, A06, A07, A08 | RN-A04 | UC-A01 | Pendente |
| NEC-A03 | RF-A01, A02, A03, A10, A11, A12 | — | RN-A04, A06, A11 | UC-A01, A03, A07, A08 | Pendente |
| NEC-A04 | RF-A10, A11, A14 | — | RN-A01, A03, A08 | UC-A05, A07 | Pendente |
| NEC-A05 | RF-A08, A09 | — | — | UC-A01, A09 | Pendente |
| NEC-A06 | RF-A04, A15 | — | — | UC-A01, A06 | Pendente |
| NEC-A07 | RF-A05 | — | — | UC-A01 | Pendente |
| NEC-A08 | RF-A19 | — | RN-A09, A10 | UC-A05, A13 | Pendente (parcial: segurança e privacidade no Módulo B) |
| NEC-A09 | RF-A16, A17 | RNF-A09 | RN-A02 | UC-A10, A11 | Pendente |
| NEC-A10 | RF-A14 | RNF-A05 | — | UC-A05 | Pendente |
| NEC-A11 | RF-A07, A18 | — | — | UC-A02, A12 | Pendente |

## 2. Matriz: requisito funcional, origem e caso de uso

| RF | Origem | Caso de uso |
|---|---|---|
| RF-A01 | NEC-A01, A02, A03 | UC-A01 |
| RF-A02 | NEC-A03 | UC-A01 |
| RF-A03 | NEC-A03, DEC-A06 | UC-A03 |
| RF-A04 | NEC-A02, A06 | UC-A01 |
| RF-A05 | NEC-A07 | UC-A01 |
| RF-A06 | INT-01, DEC-A08 | UC-A04 |
| RF-A07 | NEC-A11, DEC-A05 | UC-A02 |
| RF-A08 | NEC-A05 | UC-A01 |
| RF-A09 | NEC-A05 | UC-A09, UC-A07 |
| RF-A10 | NEC-A03, A04, DEC-A06 | UC-A07 |
| RF-A11 | NEC-A03, A04 | UC-A07 |
| RF-A12 | NEC-A03 | UC-A08 |
| RF-A13 | NEC-A04, HIP07 | — (fora desta versão) |
| RF-A14 | NEC-A10, A04 | UC-A05 |
| RF-A15 | NEC-A06 | UC-A06 |
| RF-A16 | NEC-A09, DEC-A03 | UC-A10 |
| RF-A17 | NEC-A09 | UC-A11 |
| RF-A18 | NEC-A11 | UC-A12 |
| RF-A19 | NEC-A08, RN-A10 | UC-A13 |

## 3. Verificações realizadas

| Pergunta | Resultado |
|---|---|
| Todo requisito funcional tem origem conhecida? | Sim. Todos os RF-A01 a RF-A19 têm NEC, decisão ou interface de origem |
| Toda necessidade tem requisito? | Sim. NEC-A01 a NEC-A11 têm ao menos um requisito, e NEC-A08 só é atendida em parte (depende do Módulo B) |
| Todo caso de uso tem requisito? | Sim. UC-A01 a UC-A13 têm RF associados (ver catálogo da etapa 6) |
| Todo requisito funcional está em algum caso de uso? | Sim, exceto RF-A13, retirado desta versão. Os RNF são transversais e não pertencem a um caso de uso |
| Há requisito sem origem em necessidade? | RF-A06 vem de interface (INT-01) e decisão (DEC-A08), não de uma necessidade; RF-A13 depende de hipótese (HIP07) |

## 4. Lacunas e pontos de atenção

- NEC-A08 (proteção de dados e localização): cobertura parcial; os requisitos de segurança e privacidade serão do Módulo B.
- RF-A06 e UC-A04 dependem de o Módulo B definir como recebe o encaminhamento (INT-01).
- RF-A13 foi retirado desta versão (DEF-A05).
- Origem de várias necessidades é INF ou HIP; nenhuma foi confirmada por envolvido real (D02).
- A matriz será estendida na etapa 8 com os defeitos (DEF) que afetarem cada requisito.
