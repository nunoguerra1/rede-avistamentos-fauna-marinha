# 06 · Modelagem (Etapa 6)

Um arquivo por módulo:

- [Módulo A — Avistamentos](modulo-a.md)
- [Módulo B — Encalhes](modulo-b.md)

Os diagramas ficam em `diagramas/`, um por módulo, por legibilidade:

| Módulo | Código-fonte (PlantUML) | Imagem |
|---|---|---|
| A — Avistamentos | `diagramas/src/casos-de-uso-modulo-a.puml` | `diagramas/export/casos-de-uso-modulo-a.png` |
| B — Encalhes | `diagramas/src/casos-de-uso-modulo-b.puml` | `diagramas/export/casos-de-uso-modulo-b.png` |

Os dois diagramas se ligam pela interface INT-01: UC-A04 inclui UC-B04, e os dois casos aparecem nos dois diagramas.
A visão integrada anterior (`diagramas/src/casos-de-uso.puml` e `diagramas/export/casos-de-uso.png`) fica apenas como
histórico do item 9 do plano; os diagramas por módulo são a versão de referência.

## Conferências da professora (aplicadas ao diagrama)

- Os atores são papéis **externos** ao sistema?
- Os casos de uso representam **objetivos** relevantes?
- As relações UML estão corretas (associação, include, extend)?
- O diagrama respeita os **limites do sistema**?
- Cada elemento tem respaldo em **requisitos**?

Entrega mínima: diagrama de casos de uso + descrição textual de pelo menos 2 casos de uso
Foram descritos quatro, dois por módulo: UC-A01 (Registrar avistamento), UC-A07 (Validar registro),
UC-B01 (Reportar encalhe) e UC-B05 (Realizar triagem de ocorrência).