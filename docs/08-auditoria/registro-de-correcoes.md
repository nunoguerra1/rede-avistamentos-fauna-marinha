# Registro de decisões e correções da auditoria

Para cada defeito: decisão do autor do artefato (aceita, rejeita ou investiga), justificativa, onde a correção foi feita e a
situação final (corrigido, pendente, aceito com justificativa ou não aplicável).

## Módulo A (decisões de Nuno Guerra; auditoria de José Luiz)

| DEF | Decisão | Justificativa | Correção | Situação final |
|---|---|---|---|---|
| DEF-A01 | Aceita | Dois requisitos davam status diferentes ao mesmo registro | RN-A01 e RF-A06 (etapa 4) | Corrigido |
| DEF-A02 | Aceita | Sem perfis definidos, RF-A19 não era testável | RN-A10 (etapa 4) | Pendente: alinhar com RNF-B03 do Módulo B |
| DEF-A03 | Aceita | "Condição" não existe no registro do Módulo A | RF-A15 (etapa 4) | Corrigido |
| DEF-A04 | Aceita com justificativa | Catálogo de espécies aumentaria o escopo sem dado real de apoio; espécie fica em texto livre e o validador registra os nomes | RNF-A03 e RF-A11 (etapa 4) | Aceito com justificativa; catálogo fica como trabalho futuro |
| DEF-A05 | Aceita | Efeito da união e valor de duplicidade indefinidos; o Módulo B trata duplicidade em RF-B08 | RF-A13 retirado (etapas 4, 5, 6 e 7) | Corrigido (escopo reduzido) |
| DEF-A06 | Aceita | Consulta passa a exigir autenticação, coerente com DEC-A05 e com a proteção de dados | RF-A14, RN-A08, RN-A09 (etapa 4) | Corrigido; consulta aberta a visitantes fica como trabalho futuro |
| DEF-A07 | Aceita | Faltava definir os dados enviados ao Módulo B | RF-A06 (etapa 4) | Pendente: confirmar com RF-B05 e RNF-B02 |
| DEF-A08 | Aceita | Conta incorreta: 120 Mbit a 1 Mbps levam 120 s | RNF-A06 (PR 13) | Corrigido |
| DEF-A09 | Aceita | O resultado passa a ser exibido na lista do observador, alinhado a UC-A09, sem prazo sem justificativa | RF-A09 (etapa 4) | Corrigido |
| DEF-A10 | Aceita | O campo "local de partida" não existia | RF-A05 (etapa 4) e UC-A01 (etapa 6) | Corrigido |
| DEF-A11 | Aceita | Fluxos citavam casos de uso sem relação no diagrama | UC-A01 (fluxo 1e), diagrama (extend UC-A13 e UC-A07) | Corrigido; Diagrama dividido por módulo (PR 17). |
| DEF-A12 | Aceita | T2 não foi aplicada; ACH03 só recomenda indicadores | NEC-A05 (PR 13) e NEC-A11 (etapa 3) | Corrigido |
| DEF-A13 | Aceita | Faltavam a referência do WCAG e uma justificativa honesta do volume | RNF-A04, RNF-A05 e RA5 | Corrigido |
| DEF-A14 | Aceita | A coluna "Decisão" não indicava que dependia do parceiro; método de MoSCoW diferente do B | Etapa 5 do A | Corrigido no Módulo A; padronização com o B no `consolidado.md` |
| DEF-A15 | Aceita com justificativa | O administrador pode remover registros (RF-A17); correção e exclusão pelo titular dependem de decisão de escopo | Pendência na etapa 4 | Aceito com justificativa (limitação) |

## Módulo B (decisões de José Luiz; auditoria de Nuno Guerra)

| DEF | Decisão | Justificativa | Correção | Situação final |
|---|---|---|---|---|
| DEF-B01 a DEF-B15 | Sem resposta | O autor do Módulo B não respondeu à auditoria dentro do prazo da entrega | Nenhuma | Pendente. Os defeitos seguem abertos como registrados na auditoria do Módulo B e estão declarados como limitação |