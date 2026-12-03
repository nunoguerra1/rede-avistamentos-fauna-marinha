# Etapa 7 · Módulo A — Rastreabilidade

> Autor: Nuno Guerra · Auditoria: José Luiz (etapa 8) · Status: revisado após a auditoria (DEF-A01 a DEF-A15)

A coluna "Situação da revisão" registra o resultado da auditoria da etapa 8 ([auditoria do Módulo A](../08-auditoria/auditoria-modulo-a.md)
e [registro de correções](../08-auditoria/registro-de-correcoes.md)).

## 1. Matriz: necessidade, requisitos e casos de uso

| Necessidade | Requisitos funcionais | RNF | Regras | Casos de uso | Situação da revisão |
|---|---|---|---|---|---|
| NEC-A01 | RF-A01 | RNF-A03, A04 | — | UC-A01 | Revisado. DEF-A04 aceito com justificativa (RNF-A03); DEF-A13 corrigido (RNF-A04) |
| NEC-A02 | RF-A01, A04 | RNF-A01, A02, A06, A07, A08 | RN-A04 | UC-A01 | Revisado. DEF-A08 corrigido (RNF-A06); DEF-A11 corrigido (UC-A01) |
| NEC-A03 | RF-A01, A02, A03, A10, A11, A12 | — | RN-A04, A06, A11 | UC-A01, A03, A07, A08 | Revisado. DEF-A04 aceito com justificativa (RF-A11); DEF-A11 corrigido |
| NEC-A04 | RF-A10, A11, A14 | — | RN-A01, A03, A08 | UC-A05, A07 | Revisado. DEF-A01, DEF-A05 e DEF-A06 corrigidos |
| NEC-A05 | RF-A08, A09 | — | — | UC-A01, A09 | Revisado. DEF-A09 e DEF-A12 corrigidos |
| NEC-A06 | RF-A04, A15 | — | — | UC-A01, A06 | Revisado. DEF-A03 corrigido |
| NEC-A07 | RF-A05 | — | — | UC-A01 | Revisado. DEF-A10 corrigido |
| NEC-A08 | RF-A19 | — | RN-A09, A10 | UC-A05, A13 | Revisado com pendência. DEF-A06 corrigido; DEF-A02 pendente (alinhar RN-A10 com RNF-B03); DEF-A15 aceito com justificativa. Cobertura parcial: segurança e privacidade no Módulo B |
| NEC-A09 | RF-A16, A17 | RNF-A09 | RN-A02 | UC-A10, A11 | Revisado. Nenhum defeito apontado |
| NEC-A10 | RF-A14 | RNF-A05 | — | UC-A05 | Revisado. DEF-A06 e DEF-A13 corrigidos |
| NEC-A11 | RF-A07, A18 | — | — | UC-A02, A12 | Revisado. DEF-A12 corrigido |

## 2. Matriz: requisito funcional, origem e caso de uso

| RF | Origem | Caso de uso | Defeitos da auditoria |
|---|---|---|---|
| RF-A01 | NEC-A01, A02, A03 | UC-A01 | — |
| RF-A02 | NEC-A03 | UC-A01 | — |
| RF-A03 | NEC-A03, DEC-A06 | UC-A03 | — |
| RF-A04 | NEC-A02, A06 | UC-A01 | — |
| RF-A05 | NEC-A07 | UC-A01 | DEF-A10 (corrigido) |
| RF-A06 | INT-01, DEC-A08 | UC-A04 | DEF-A01 (corrigido); DEF-A07 (pendente: confirmar com RF-B05 e RNF-B02) |
| RF-A07 | NEC-A11, DEC-A05 | UC-A02 | — |
| RF-A08 | NEC-A05 | UC-A01 | — |
| RF-A09 | NEC-A05 | UC-A09, UC-A07 | DEF-A09 (corrigido) |
| RF-A10 | NEC-A03, A04, DEC-A06 | UC-A07 | — |
| RF-A11 | NEC-A03, A04 | UC-A07 | DEF-A04 (aceito com justificativa) |
| RF-A12 | NEC-A03 | UC-A08 | — |
| RF-A13 | NEC-A04, HIP07 | — (fora desta versão) | DEF-A05 (corrigido: retirado da versão) |
| RF-A14 | NEC-A10, A04 | UC-A05 | DEF-A06 (corrigido) |
| RF-A15 | NEC-A06 | UC-A06 | DEF-A03 (corrigido) |
| RF-A16 | NEC-A09, DEC-A03 | UC-A10 | — |
| RF-A17 | NEC-A09 | UC-A11 | — |
| RF-A18 | NEC-A11 | UC-A12 | — |
| RF-A19 | NEC-A08, RN-A10 | UC-A13 | DEF-A02 (pendente: alinhar com RNF-B03) |

Defeitos que não afetam um RF específico: DEF-A08 e DEF-A13 (RNF), DEF-A11 (diagrama e fluxos), DEF-A12 (necessidades),
DEF-A14 (priorização) e DEF-A15 (limitação registrada na etapa 4).

## 3. Verificações realizadas

| Pergunta | Resultado |
|---|---|
| Todo requisito funcional tem origem conhecida? | Sim. Todos os RF-A01 a RF-A19 têm NEC, decisão ou interface de origem |
| Toda necessidade tem requisito? | Sim. NEC-A01 a NEC-A11 têm ao menos um requisito, e NEC-A08 só é atendida em parte (depende do Módulo B) |
| Todo caso de uso tem requisito? | Sim. UC-A01 a UC-A13 têm RF associados (ver catálogo da etapa 6) |
| Todo requisito funcional está em algum caso de uso? | Sim, exceto RF-A13, retirado desta versão. Os RNF são transversais e não pertencem a um caso de uso |
| Há requisito sem origem em necessidade? | RF-A06 vem de interface (INT-01) e decisão (DEC-A08), não de uma necessidade; RF-A13 depende de hipótese (HIP07) |
| Todo defeito da auditoria tem situação final? | Sim. 13 corrigidos ou aceitos com justificativa; DEF-A02 e DEF-A07 pendentes, ambos dependentes de alinhamento com o Módulo B |

## 4. Lacunas e pontos de atenção

- NEC-A08 (proteção de dados e localização): cobertura parcial; os requisitos de segurança e privacidade estão no Módulo B.
- RF-A06 e UC-A04 dependem de o Módulo B confirmar como recebe o encaminhamento (INT-01, DEF-A07 pendente).
- RF-A13 foi retirado desta versão (DEF-A05).
- Origem de várias necessidades é INF ou HIP; nenhuma foi confirmada por envolvido real (D02).
