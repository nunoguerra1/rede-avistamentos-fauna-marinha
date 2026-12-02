# Etapa 7 · Módulo B — Rastreabilidade

> Autor: José Luiz · Revisor: parceiro · Status: rascunho em revisão

## 1. Matriz: necessidade, requisitos e casos de uso

Os vínculos partem dos [achados da elicitação](../02-envolvidos-e-elicitacao/modulo-b.md#6-registro-dos-achados-documentais-t1), da [análise das necessidades](../03-necessidades/modulo-b.md) e da [cobertura da especificação](../04-requisitos/modulo-b.md#5-cobertura-das-necessidades). A tabela reúne a cobertura declarada e as origens explícitas que a complementam. Os UC seguem os RF do [catálogo](../06-casos-de-uso/modulo-b.md); os controles transversais estão na seção 2.

| Necessidade | Requisitos funcionais | RNF | Regras | Casos de uso | Situação da revisão |
|---|---|---|---|---|---|
| NEC-B01 · INF · ACH-B01, ACH-B07, HIP01 | RF-B01, RF-B03 | — | RN-B01 | UC-B01, UC-B03 | Pendente. Reporte contemplado; destino depende da cobertura |
| NEC-B02 · INF · ACH-B02, ACH-B03, T4 | RF-B01, RF-B02, RF-B06 | — | RN-B01 | UC-B01, UC-B05 | Pendente. Aceita lacunas; mínimo útil em discussão (DUV10) |
| NEC-B03 · DOC · ACH-B02, RB1 (trecho indexado) | RF-B02, RF-B06 | — | RN-B01 | UC-B01, UC-B05 | Pendente. Dados disponíveis e complemento contemplados; fonte com acesso limitado |
| NEC-B04 · INF · ACH-B04, ACH-B07, ACH-B09, T4 | RF-B03, RF-B04 | — | RN-B03, RN-B04 | UC-B03 | Pendente. Parcial sem equipe apta ou destino alternativo (DUV01 a DUV03, DUV09) |
| NEC-B05 · INF · ACH-B04, ACH-B11, T4 | RF-B05 a RF-B08 | RNF-B01, RNF-B05, RNF-B06 | RN-B02, RN-B05, RN-B06 | UC-B04, UC-B05, UC-B08, UC-B10 | Pendente. Triagem e origem contempladas; repasse depende de INT-01, vínculo é Should e retorno é Could |
| NEC-B06 · INF · ACH-B05, ACH-B11 | RF-B04, RF-B09, RF-B10 | RNF-B05 | RN-B04, RN-B08 | UC-B02, UC-B03, UC-B07 | Pendente. Acompanhamento e desfecho contemplados; cobertura parcial sem aceite |
| NEC-B07 · HIP · T4; T2 e T3 citadas como roteiros | RF-B01, RF-B11 | RNF-B01 | RN-B07 | UC-B01, UC-B06 | Pendente. Retorno direto contemplado; avisos encaminhados e prazo dependem de INT-01 e DUV08 |
| NEC-B08 · HIP · HIP07, T4 | RF-B08, RF-B11 | RNF-B02, RNF-B05, RNF-B06 | RN-B05 | UC-B06, UC-B08 | Pendente. Vínculo em RF-B08 é Should e os critérios de comparação seguem em aberto (DUV07) |
| NEC-B09 · INF · ACH-B09, ACH-B10, DUV04 | RF-B11, RF-B12 | RNF-B01 a RNF-B04, RNF-B06 | RN-B07 | UC-B06, UC-B09 | Pendente. Cobertura parcial; avaliação de sensibilidade, permissões e retenção em aberto |
| NEC-B10 · INF · ACH-B07, ACH-B08, ACH-B11 | RF-B12 | — | RN-B07, RN-B09 | UC-B09 | Pendente. Resumos dependem de RF-B12 (Should) e dos trechos atendidos |

## 2. Matriz: requisito funcional, origem e caso de uso

A origem vem da linha de cada item na [especificação](../04-requisitos/modulo-b.md). A prioridade vem da [priorização de Encalhes](../05-priorizacao-e-conflitos/modulo-b.md) e é conferida com a [consolidação MoSCoW](../05-priorizacao-e-conflitos/consolidado.md). Os critérios abaixo resumem as verificações previstas na especificação.

| RF | Origem | Caso de uso | MoSCoW | Critério de aceitação |
|---|---|---|---|---|
| RF-B01 | NEC-B01, NEC-B02, DEC-B05, HIP01 | UC-B01 | Must | Aceitar sem cadastro nem contato; emitir ID e comprovante distintos; recusar se faltar local ou se não houver descrição nem condição observada |
| RF-B02 | NEC-B02, NEC-B03, DEC-B06, ACH-B02, ACH-B03 | UC-B01 | Must | Aceitar local aproximado e dados opcionais ausentes; manter horário de observação desconhecido e registrar o recebimento |
| RF-B03 | NEC-B01, NEC-B04, DEC-B01 a DEC-B03, DEC-B08, ACH-B07 | UC-B03 | Must | Sem RF-B12, localizar avisos por papel autorizado; registrar destino, espera e aceite com data |
| RF-B04 | NEC-B04, NEC-B06, DEC-B02, DEC-B08, HIP08 | UC-B03 | Must | Manter aviso sem equipe visível à coordenação; registrar tentativas sem transferir responsabilidade antes do aceite |
| RF-B05 | INT-01, RF-A06, RN-A07, DEC-B07, NEC-B05 | UC-B04 | Must | Criar caso com origem e dados autorizados; reenvio do mesmo ID sem novo caso |
| RF-B06 | NEC-B02, NEC-B03, NEC-B05, DEC-B03, DEC-B06, ACH-B04 | UC-B05 | Must | Após aceite, registrar triagem, classificação, justificativa e complementos preservando o relato |
| RF-B07 | INT-01, NEC-B05, CON-B02, DEC-B07 | UC-B10 | Could | Manter a responsabilidade até o aceite; registrar o resultado e o motivo de recusa, se houver |
| RF-B08 | NEC-B08, NEC-B05, DEC-B09, HIP07, CON-B05 | UC-B08 | Should | Vincular sem perder relatos ou comprovantes; manter avisos distintos separados |
| RF-B09 | NEC-B06, DEC-B08, ACH-B05, ACH-B11 | UC-B02 | Must | Sem RF-B12, consultar casos assumidos com permissão; atualizar situação e providência com data e responsável |
| RF-B10 | NEC-B06, DEC-B08, ACH-B05 | UC-B07 | Must | Exigir desfecho e origem ou justificativa; exigir aceite para encerrar por encaminhamento |
| RF-B11 | NEC-B07, NEC-B09, DEC-B05, DEC-B10, CON-B04 | UC-B06 | Must | Isolar o retorno pelo comprovante com avisos separados; verificar após vínculo se RF-B08 estiver disponível; recusar comprovante inválido sem revelar o aviso |
| RF-B12 | NEC-B10, DEC-B10, ACH-B07, ACH-B08 | UC-B09 | Should | Filtrar casos autorizados e contar cada caso uma vez, omitindo contato e posição precisa |

UC-B01 e UC-B05 têm descrição textual completa. UC-B05 também referencia RF-B03 e RF-B09 como apoio à triagem (aceite e consulta do caso). Os demais vínculos da tabela seguem o catálogo.

| RNF | Origem | MoSCoW | Comportamento e critério de verificação |
|---|---|---|---|
| RNF-B01 | NEC-B05, NEC-B09, DUV03, DUV04, ACH-B11, DEC-B05 | Must | UC-B01, UC-B05 e UC-B06: exigir autenticação individual nas operações restritas e conferir a autoria das alterações. O reporte direto dispensa cadastro. Na consulta do notificante, conferir o comprovante individual protegido e o bloqueio de tentativas inválidas |
| RNF-B02 | NEC-B09, RES-B04, DUV04, DEC-B10, R10, ACH-B09, RN-A09 | Must | Encaminhamento, triagem e consultas (UC-B03 a UC-B06 e UC-B09); conferir acesso por papel, recusa e isolamento antes do vínculo e depois, se disponível |
| RNF-B03 | NEC-B09, DUV04, CON-B03, ACH-B10, RN-A10, RF-A19 | Must | Triagem e consultas (UC-B05, UC-B06 e UC-B09); restringir precisão e anexos em casos sensíveis ou ainda não avaliados |
| RNF-B04 | NEC-B09, RES-B04, R10, ACH-B09 | Must | Reporte, repasse e guarda (UC-B01 e UC-B04); inspecionar transmissão, armazenamento e cópias quanto à leitura sem autorização |
| RNF-B05 | NEC-B05, NEC-B06, NEC-B08, ACH-B11, DEC-B07 a DEC-B09 | Must | Conferir autoria, datas e valores nas mudanças rastreadas em UC-B03, UC-B05, UC-B02 e UC-B07. No recebimento (UC-B04) e no retorno opcional (UC-B10), aplicar aos eventos previstos de encaminhamento, classificação, aceite, situação ou desfecho, conforme RN-B06 e RN-B08. Incluir o evento de UC-B08 se disponível |
| RNF-B06 | NEC-B05, NEC-B09, DUV04, ACH-B11, DEC-B09, DEC-B10 | Must | Preservar relato e origem no recebimento (UC-B04) e distinguir relato de avaliação na reclassificação (UC-B05) e no retorno opcional (UC-B10), conforme RN-B06. Recusar leitura da trilha sem permissão e impedir edição ou exclusão de eventos anteriores. Conferir a preservação dos relatos e do histórico também em UC-B08 se disponível |

RNF-B01 a RNF-B04 são compartilhados e complementam RN-A09, RN-A10 e RF-A19 conforme o controle aplicável. RNF-B05 e RNF-B06 cobrem a trilha de Encalhes. Os vínculos partem das operações protegidas; os RNF não exigem UC próprios.

| Regra | Origem | MoSCoW | Requisitos vinculados |
|---|---|---|---|
| RN-B01 | NEC-B02, NEC-B03, DEC-B05, DEC-B06 | Must | RF-B01, RF-B02, RF-B06 |
| RN-B02 | NEC-B05, HIP04, DEC-B03, DEC-B07, INT-01 | Must | RF-B05, RF-B06, RF-B07, RNF-B01, RNF-B05 |
| RN-B03 | NEC-B04, HIP08, DEC-B01 a DEC-B03, DEC-B08 | Must | RF-B03, RF-B04, RNF-B05 |
| RN-B04 | NEC-B04, NEC-B06, DEC-B06, DEC-B08 | Must | RF-B01, RF-B03, RF-B06, RF-B09, RF-B10 |
| RN-B05 | NEC-B05, NEC-B08, CON-B05, DEC-B09 | Should | RF-B08, RF-B11, RF-B12, RNF-B02, RNF-B05, RNF-B06 |
| RN-B06 | NEC-B05, CON-B02, DEC-B07, INT-01 | Must | RF-B05 a RF-B07, RNF-B05, RNF-B06 |
| RN-B07 | NEC-B07, NEC-B09, CON-B03, CON-B04, DEC-B10, DUV04 | Must | RF-B11, RF-B12, RNF-B01, RNF-B02, RNF-B03 |
| RN-B08 | NEC-B06, DEC-B07, DEC-B08, ACH-B05 | Must | RF-B07, RF-B09, RF-B10, RNF-B05 |
| RN-B09 | DEC-B04, RES-B01 a RES-B03, NEC-B10 | Must | RF-B01 a RF-B05, RF-B09, RF-B10, RF-B12 |

As regras são conferidas pelos critérios dos itens vinculados. RN-B05 é obrigatória quando RF-B08 estiver disponível. A consulta básica de RF-B03 e RF-B09 independe de RF-B12; o encerramento regular em RF-B10 independe de RF-B07. Em RF-B11 e RNF-B02, o isolamento é verificável com avisos separados. As conferências de vínculo em RF-B11, RNF-B02, RNF-B05 e RNF-B06 são repetidas se RF-B08 estiver na versão.

## 3. Verificações realizadas

| Pergunta | Resultado |
|---|---|
| Toda necessidade tem requisito? | Sim. As dez necessidades têm ao menos um RF. Foram preservadas 1 DOC, 7 INF, 2 HIP e 0 CONF |
| Todo requisito e regra têm origem? | Sim. Os 12 RF, seis RNF e nove RN têm origem identificada. ACH-B06 chega à especificação via DEC-B01, que fundamenta RF-B03 e RN-B03 |
| Todo RF está em um caso de uso? Todo caso tem RF? | Sim. O catálogo e a matriz vinculam os 12 RF aos dez UC de Encalhes. O diagrama representa os dez UC e seus relacionamentos. UC-B01 e UC-B05 têm descrição textual completa |
| Há requisitos sem critério? | Os 12 RF têm critérios de aceitação e os seis RNF têm critérios de verificação. RNF-B01 ainda depende de parâmetros para tentativas inválidas e imprevisibilidade. A condição de encerramento de RF-B10 precisa de definição operacional |
| Quais prioridades foram conferidas? | Encalhes soma 23 Must, 3 Should e 1 Could em 27 itens. O consolidado soma 44 Must, 17 Should, 5 Could e 0 Won't have this time em 66 itens |
| Onde entram restrições e conflitos? | RES-B01 a RES-B03 fundamentam DEC-B04 e RN-B09; RES-B04 consta em RNF-B02 e RNF-B04; RES-B05 chega ao encaminhamento por DEC-B02. As recomendações de CON-B01 a CON-B05 estão na seção 4 da priorização de Encalhes, com os RF e as regras de cada alternativa |

## 4. Lacunas e pontos de atenção

- **INT-01.** DEC-A08, RF-A06 e RN-A07 fundamentam UC-A04, que estende UC-A01. No [diagrama integrado](../../diagramas/export/casos-de-uso.png), UC-A04 inclui UC-B04 para receber a suspeita com origem e dados autorizados (NEC-B05, DEC-B07, RF-B05, RN-B02). RF-B06 e UC-B05 registram a avaliação separada do relato, conforme RN-B06 e CON-B02. O repasse inicial é Must. O retorno RF-B07/UC-B10 é Could e segue sem contraparte em Avistamentos. Campos autorizados, confirmação de entrega, recuperação em caso de falha e retorno permanecem em alinhamento.
- **Cobertura e verificação.** A [auditoria de Encalhes já integrada](../08-auditoria/auditoria-modulo-b.md) aponta que a consulta básica aparece nos critérios de RF-B03 e RF-B09 e em UC-B05, sem RF ou UC próprio. RN-B07 e RNF-B03 preveem avaliação de sensibilidade sem RF correspondente; RF-B03 pressupõe a gestão de equipes, cobertura e perfis. Recomenda-se avaliar essas lacunas e os critérios de RNF-B01 e RF-B10 na revisão dos artefatos de origem.
- **Evidência.** RB1 não pôde ser reaberta diretamente; NEC-B03 conserva DOC conforme a etapa 3, com a limitação de acesso declarada. Em NEC-B07, T2 e T3 são roteiros não aplicados. T4 é hipotética. D02 limita esta conferência à documentação e ao cenário, sem implementação, testes executados ou validação real.
- **Referências a revisar.** A seção 6 das necessidades e a seção 1 dos casos de uso de Encalhes ainda descrevem o alvo antigo UC-B01 e o diagrama provisório. O PlantUML vigente aponta para UC-B04. O glossário contém duas definições de cada termo, “Avistamento” e “Encalhe”. Recomenda-se alinhar essas referências e consolidar as definições em revisão conjunta.
- **Pontos reservados à Etapa 8.** A seção 4 da consolidação MoSCoW registra os cinco pontos para auditoria. Além de INT-01, ficam nessa revisão RF-A10/RN-A11, os passos opcionais em UC-A01 e UC-A07 e a proteção da localização na exportação. O PR #18 alterou RNF-A06 para 10 s sem mídia e 60 s com até três fotos de 2 MB a 1 Mbps. O consolidado ainda descreve o critério anterior; a revisão deve reconciliar a referência com a especificação vigente.
