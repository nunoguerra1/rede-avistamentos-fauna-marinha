# 09 · Uso de ferramentas de IA

| Ferramenta | Finalidade | Onde foi usada | Como foi revisado criticamente |
|---|---|---|---|
| Claude (Anthropic) | Estrutura do repositório, templates e plano de PRs | PR 0 | Revisão cruzada via PR |
| Claude (Anthropic) | Pesquisa web de fontes e redação do rascunho de contexto e escopo | PR 1 (`docs/01`, `docs/referencias.md`) | Conferência dos fatos nas fontes R1 a R9 e revisão via PR |
| Claude (Anthropic) | Pesquisa de fontes, rascunho de envolvidos, roteiros e modelos de convite do Módulo A | PR 2 (`docs/02-.../modulo-a.md`) | Conferência dos achados nas fontes RA1 a RA4 e revisão via PR |
| Claude (Anthropic) | Rascunho das necessidades, restrições, dúvidas e conflitos do Módulo A | PR 4 (`docs/03-necessidades/`) | Conferência da origem de cada NEC nos achados ACH e referências, e revisão via PR |
| Claude (Anthropic) | Rascunho dos requisitos funcionais, não funcionais e regras do Módulo A | PR 6 (`docs/04-requisitos/modulo-a.md`) | Conferência da origem de cada requisito nas NEC e revisão cruzada pelo parceiro pendente |
| Claude (Anthropic) | Rascunho da priorização MoSCoW e dos conflitos do Módulo A | PR 7 (`docs/05-priorizacao-e-conflitos/modulo-a.md`) | Conferência dos critérios contra os requisitos e revisão cruzada pelo parceiro pendente |
| Claude (Anthropic) | Rascunho do diagrama de casos de uso (PlantUML), do catálogo e das descrições UC-A01 e UC-A07 | PR 8 (`diagramas/`, `docs/06-casos-de-uso/`) | Conferência do diagrama contra os requisitos e revisão cruzada pelo parceiro pendente |
| Codex (OpenAI) | Pesquisa documental, organização das evidências e elaboração do mapa de envolvidos, dos roteiros e do cenário hipotético de Encalhes | Item 3 de `PLANO-DE-PRS.md` (`docs/02-envolvidos-e-elicitacao/modulo-b.md`, índice da etapa e `docs/referencias.md`) | Conferência dos achados, links e identificadores pelo Codex. Revisão humana inicial com ajustes solicitados. Revisão cruzada pelo colega pendente. |
| Codex (OpenAI) | Organização, análise e elaboração das necessidades, restrições, hipóteses, dúvidas e conflitos de Encalhes | Item 5 de `PLANO-DE-PRS.md` (`docs/03-necessidades/modulo-b.md` e índice da etapa) | O Codex conferiu as origens de cada NEC nos achados, hipóteses e instrumentos da etapa 2, os níveis de evidência e os identificadores. Revisão cruzada pelo colega pendente. |
| Codex (OpenAI) | Análise das necessidades e elaboração das propostas de decisões, requisitos funcionais, não funcionais e regras de negócio de Encalhes | Item 7 de `PLANO-DE-PRS.md` (`docs/03-necessidades/modulo-b.md`, `docs/04-requisitos/modulo-a.md`, `docs/04-requisitos/modulo-b.md` e índice da etapa) | O Codex conferiu origens, critérios de aceitação e verificação, cobertura das necessidades e dependências de Avistamentos. Revisão cruzada pelo colega pendente. |
| Codex (OpenAI) | Análise de dependências, propostas de priorização MoSCoW e avaliação das alternativas para os conflitos de Encalhes | Item 8 de `PLANO-DE-PRS.md` (`docs/03-necessidades/modulo-b.md`, `docs/04-requisitos/`, `docs/05-priorizacao-e-conflitos/`) | O Codex conferiu as prioridades e as alternativas contra os requisitos e as necessidades, e comparou INT-01 e os controles compartilhados com Avistamentos. Revisão cruzada pelo colega pendente. |

Declaração: a equipe revisa, adapta e assume a responsabilidade por todos os artefatos entregues.
Nenhuma entrevista, observação ou validação que não ocorreu é apresentada como real.
Cada novo uso de IA deve ganhar uma linha nesta tabela no mesmo PR em que acontecer.
