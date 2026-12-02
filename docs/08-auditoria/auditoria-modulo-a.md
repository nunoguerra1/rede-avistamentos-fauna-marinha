# Etapa 8 · Auditoria do Módulo A (Avistamentos)

> Responsável pela entrega: José Luiz · Autor do módulo auditado: Nuno Guera · Status: rascunho em revisão crítica

## 1. Método

A proposta foi preparada com apoio do Codex a partir dos artefatos de Avistamentos das etapas 2 a 7 e dos documentos compartilhados vigentes em `4a7a059` (PR #19). A conferência documental seguiu os [critérios da etapa 8](criterios.md). A revisão crítica por José Luiz está pendente.

Foram confrontados 11 NEC, 19 RF, nove RNF, 11 RN, as decisões, prioridades, o catálogo de 13 casos de uso e as descrições de UC-A01 e UC-A07 com a matriz de rastreabilidade. O PlantUML e o PNG integrado foram comparados. A conferência não envolveu execução de testes ou validação com envolvidos. Os achados de Encalhes entram somente como referência quando afetam Avistamentos.

Na elicitação, o resumo de RA1 sustenta ACH01 e ACH02, o artigo RA2 sustenta ACH03, a reportagem RA3 sustenta ACH04 como relato publicado e o PDF de RA4 identifica o grupo de mensagens usado em ACH05. A consulta não conseguiu reabrir, pelos endereços registrados, o espelho DOAJ de RA1 nem R1, R4, R6 e R7. A pertinência dessas referências foi examinada pelo texto do repositório, sem confirmação direta do conteúdo inacessível. [RA1](https://revistas.ufpr.br/made/article/view/83306) · [RA2](https://revistas.ufpr.br/made/article/download/80466/49161/365641) · [RA3](https://revistapesquisa.fapesp.br/presenca-de-baleias-jubarte-no-litoral-brasileiro-incentiva-a-pratica-de-avistamento/) · [RA4](https://saojose.br/wp-content/uploads/2025/05/Geovana-Maria-do-Nascimento-Miranda-1.pdf)

## 2. Resultado da revisão por artefato

| Artefato | Resultado | Defeitos |
|---|---|---|
| Etapa 2 · [Elicitação](../02-envolvidos-e-elicitacao/modulo-a.md) e [referências](../referencias.md) | Atende em parte. Envolvidos e hipóteses são identificados, T1 está documentada e T2/T3 estão declaradas como não aplicadas. Falta localizar o cenário T4 | DEF-A05 |
| Etapa 3 · [Necessidades e conflitos](../03-necessidades/modulo-a.md) | Atende quanto à formulação e à indicação de origens e níveis de evidência. Nenhuma NEC está como CONF. NEC-A05 mantém apenas HIP após o PR #18; D01, D03 e as dúvidas compartilhadas seguem pendentes | — |
| Etapa 4 · [Requisitos, regras e decisões](../04-requisitos/modulo-a.md) | Atende em parte. Os 19 RF e nove RNF têm origem e critério, e as 11 RN têm vínculos. Há critérios que deixam comportamentos relevantes sem verificação explícita | DEF-A01, DEF-A02, DEF-A04, DEF-A06, DEF-A07 |
| Etapa 5 · [Priorização](../05-priorizacao-e-conflitos/modulo-a.md) e [consolidação](../05-priorizacao-e-conflitos/consolidado.md) | Atende em parte. Avistamentos tem 21 Must, 14 Should e quatro Could. O total consolidado permanece em 66 itens (44 Must, 17 Should e cinco Could). Os três conflitos têm encaminhamento; a fila mínima e a proteção em saídas exigem ajuste de consistência | DEF-A02, DEF-A03, DEF-A04, DEF-A09 |
| Etapa 6 · [Casos de uso](../06-casos-de-uso/modulo-a.md) e [diagrama integrado](../../diagramas/export/casos-de-uso.png) | Atende em parte. Os 13 UC cobrem os 19 RF no catálogo e aparecem no diagrama. UC-A03 e UC-A08 estendem os fluxos de registro e validação sob condição; UC-A04 estende UC-A01 e inclui UC-B04. O include de UC-A06 para UC-A05 é compatível com a exportação de um conjunto consultado e filtrado, desde que a consulta faça parte do fluxo de exportação. Os passos opcionais e as permissões de saída precisam de esclarecimento | DEF-A01, DEF-A03, DEF-A04 |
| Etapa 7 · [Matriz de Avistamentos](../07-rastreabilidade/modulo-a.md) | Atende em parte. Há cobertura nos dois sentidos para os 19 RF, os 13 UC e as 11 NEC. A matriz precisa explicitar vínculos de origem ausentes e a cobertura documental já existente em Encalhes | DEF-A08 |
| [Glossário](../glossario.md) | Atende em parte. O PR #18 registra a distinção entre suspeita e encalhe confirmado, mas mantém as definições anteriores. O ponto já consta de DEF-B04 | DEF-B04 |

A matriz foi conferida contra as origens, a cobertura da especificação e o catálogo em ambos os sentidos. RF-A06 tem origem em INT-01 e DEC-A08. A ligação adicional entre RF-A09 e UC-A07 é sustentada pelo passo 7 da descrição de UC-A07, embora o catálogo relacione RF-A09 diretamente a UC-A09. Critérios e prioridades permanecem nos artefatos de origem. A matriz cita RNF-A06 pelo identificador e, portanto, não repete a meta antiga.

## 3. Resumo dos defeitos

| Código | Título | Critério | Consequência |
|---|---|---|---|
| DEF-A01 | Encaminhamento sem contrato de dados e confirmação de entrega | Completude, consistência, verificabilidade | Alta |
| DEF-A02 | Fila Must depende da ordenação por mídia Should | Consistência, verificabilidade | Alta |
| DEF-A03 | Fluxos centrais tratam funções opcionais como obrigatórias | Consistência, correção dos modelos | Alta |
| DEF-A04 | Proteção de dados na consulta e na exportação incompleta | Consistência, verificabilidade | Média |
| DEF-A05 | Cenário T4 declarado sem artefato localizável | Completude, rastreabilidade | Média |
| DEF-A06 | Critérios não cobrem todas as operações descritas | Verificabilidade | Média |
| DEF-A07 | Critérios de RNF cobrem apenas parte das condições declaradas | Verificabilidade | Média |
| DEF-A08 | Vínculos incompletos na matriz de Avistamentos | Rastreabilidade, consistência | Média |
| DEF-A09 | Consolidação cita a meta anterior de RNF-A06 | Consistência | Baixa |

## 4. Defeitos de consequência alta ou média

### DEF-A01 · Encaminhamento sem contrato de dados e confirmação de entrega

| Campo | Conteúdo |
|---|---|
| Localização | [Requisitos A](../04-requisitos/modulo-a.md), RF-A06 (linha 30) e RN-A07 (linha 74); [requisitos B](../04-requisitos/modulo-b.md), RF-B05 (linha 37); [UC-A01](../06-casos-de-uso/modulo-a.md), alternativa 4b (linha 63) |
| Critério | Completude, consistência, verificabilidade |
| Evidência | RF-A06 prevê que o registro marcado em terra não entra na fila A e é entregue com os dados informados. RF-B05 recebe uma suspeita com ID de origem e dados autorizados e prevê reenvio do mesmo ID sem novo caso. A alternativa 4b cobre o caminho regular, sem condição de confirmação, rejeição ou indisponibilidade do destino |
| Consequência (alta) | Falta verificar o fluxo Must em caso de falha ou resposta incerta. Existe risco de o aviso ficar fora da fila de Avistamentos sem recebimento confirmado em Encalhes; o texto não determina que isso ocorra |
| Ação proposta | Definir em dupla o conjunto de dados permitidos, o estado antes da confirmação, a confirmação por ID de origem e a recuperação sem duplicar o aviso. Preservar o encaminhamento de suspeita e o vínculo UC-A04 → UC-B04 |
| Situação final | Aberto |

### DEF-A02 · Fila Must depende da ordenação por mídia Should

| Campo | Conteúdo |
|---|---|
| Localização | [Requisitos A](../04-requisitos/modulo-a.md), DEC-A06, RF-A10 e RN-A11 (linhas 17, 34 e 78); [priorização A](../05-priorizacao-e-conflitos/modulo-a.md), linhas 29 e 55; [UC-A07](../06-casos-de-uso/modulo-a.md), passo 2 (linha 89) |
| Critério | Consistência, verificabilidade |
| Evidência | A descrição e o critério de RF-A10, ambos aplicáveis a um Must, exigem registros com mídia antes dos demais. O passo 2 repete esse ordenamento, e RN-A11 está como Should |
| Consequência (alta) | Sem RN-A11 a versão mínima não pode cumprir o critério escrito de RF-A10 |
| Ação proposta | Definir e verificar a fila básica com ordenação acordada, explicitando em que versão se aplica a preferência por mídia; revisar a prioridade em dupla se essa preferência for considerada indispensável |
| Situação final | Aberto |

### DEF-A03 · Fluxos centrais tratam funções opcionais como obrigatórias

| Campo | Conteúdo |
|---|---|
| Localização | [Casos de uso A](../06-casos-de-uso/modulo-a.md), UC-A01 pós-condição e passo 9 (linhas 47 e 59), UC-A07 pós-condição e passos 4 e 7 (linhas 84, 91 e 94); [priorização A](../05-priorizacao-e-conflitos/modulo-a.md), linhas 27–32 |
| Critério | Consistência, correção dos modelos |
| Evidência | UC-A01 exige confirmação ao observador (RF-A08, Should). UC-A07 exibe alertas de duplicidade (RF-A13, Could) e informa a decisão ao observador (RF-A09, Should). Esses efeitos aparecem no fluxo principal, e as comunicações aparecem nas pós-condições |
| Consequência (alta) | O caminho mínimo descrito para criar e validar um avistamento não pode ser verificado como escrito sem funções opcionais |
| Ação proposta | Separar a criação com ID e a decisão registrada das comunicações e dos alertas condicionados à versão; explicitar a ausência de mídia quando aplicável. Manter RF-A08, RF-A09 e RF-A13 com as prioridades vigentes enquanto não houver decisão conjunta |
| Situação final | Aberto |

### DEF-A04 · Proteção de dados na consulta e na exportação incompleta

| Campo | Conteúdo |
|---|---|
| Localização | [Requisitos A](../04-requisitos/modulo-a.md), RF-A14, RF-A15, RF-A19 e RN-A08 a RN-A10 (linhas 38–39, 43 e 75–77); [requisitos B](../04-requisitos/modulo-b.md), RNF-B02 e RNF-B03 (linhas 54–55); [catálogo A](../06-casos-de-uso/modulo-a.md), UC-A05 e UC-A06 (linhas 27–28) |
| Critério | Consistência, verificabilidade |
| Evidência | RF-A14 admite filtro público por situação e seu critério só menciona filtros e exibição de status. RN-A08 restringe rejeitados ao autor e ao administrador. RF-A19 cobre a precisão na consulta; RF-A15 exporta local, mas o critério só exige registros validados e as colunas listadas. RNF-B03 estende a restrição a referências, mídias e demais saídas |
| Consequência (média) | As regras de visibilidade existem, mas os critérios não demonstram que a consulta exclui dados restritos antes dos filtros nem que exportações e anexos respeitam a precisão por perfil |
| Ação proposta | Acrescentar verificações por perfil para consultas, CSV ou outra saída tabular e anexos, incluindo rejeitados, dados pessoais quando presentes e precisão de localização. Alinhar DUV04 para definir as permissões |
| Situação final | Aberto |

### DEF-A05 · Cenário T4 declarado sem artefato localizável

| Campo | Conteúdo |
|---|---|
| Localização | [Elicitação A](../02-envolvidos-e-elicitacao/modulo-a.md), linhas 34–41 e seções 4 a 7 |
| Critério | Completude, rastreabilidade |
| Evidência | O plano marca T4 como adotada e D02 aponta T1 e T4 como base. O arquivo contém roteiros T2/T3, achados T1, hipóteses e limitações, sem apresentar ou referenciar o cenário de Avistamentos |
| Consequência (média) | O leitor não consegue reconstituir a parte da análise atribuída ao cenário declarado |
| Ação proposta | Vincular o cenário hipotético se ele já existir ou ajustar o status de T4 para refletir o que está documentado; manter T2 e T3 como não aplicadas |
| Situação final | Aberto |

### DEF-A06 · Critérios não cobrem todas as operações descritas

| Campo | Conteúdo |
|---|---|
| Localização | [Requisitos A](../04-requisitos/modulo-a.md), DEC-A03, RF-A11, RF-A16 a RF-A18 e RN-A02 (linhas 14, 35, 40–42 e 69); [catálogo A](../06-casos-de-uso/modulo-a.md), UC-A10 a UC-A12 (linhas 32–34) |
| Critério | Verificabilidade |
| Evidência | O critério de RF-A11 verifica status e autoria, mas não exige a espécie confirmada ou o motivo da rejeição. RF-A16 verifica só a revogação, embora inclua cadastrar instituições e aprovar validadores; DEC-A03 atribui às instituições o cadastro dos validadores, e UC-A10 só lista o administrador. RF-A17 descreve ocultar ou remover, mas só verifica a ocultação. RF-A18 prevê totais de registros por período, mas só verifica totais por tipo de observador |
| Consequência (média) | A verificação pode passar sem cobrir partes da descrição, e a entrada do candidato a validador fica ambígua entre decisão, requisito e modelo |
| Ação proposta | Especificar cenários de aceitação por operação e esclarecer quem cadastra o candidato, quem aprova e como a revogação afeta fila e validação. Separar ocultação de remoção e explicitar a política de retenção aplicável |
| Situação final | Aberto |

### DEF-A07 · Critérios de RNF cobrem apenas parte das condições declaradas

| Campo | Conteúdo |
|---|---|
| Localização | [Requisitos A](../04-requisitos/modulo-a.md), RNF-A02, RNF-A08 e RNF-A09 (linhas 54, 60–61); [UC-A01](../06-casos-de-uso/modulo-a.md), exceção 6e (linha 71) |
| Critério | Verificabilidade |
| Evidência | RNF-A02 requer ausência de rolagem horizontal na tela de 360 px; o critério lista tamanhos e telas sem explicitar o resultado de aprovação. RNF-A08 testa a queda antes do envio; UC-A01 prevê falha durante o envio. RNF-A09 exige cópia diária, mas o critério mede somente a restauração |
| Consequência (média) | Os critérios atuais podem deixar sem verificação a rolagem na largura mínima, a preservação dos dados durante o envio e a periodicidade das cópias |
| Ação proposta | Declarar o resultado esperado em 360 px, incluir perda de conexão durante a submissão e verificar a frequência das cópias separadamente do tempo de restauração |
| Situação final | Aberto |

### DEF-A08 · Vínculos incompletos na matriz de Avistamentos

| Campo | Conteúdo |
|---|---|
| Localização | [Matriz A](../07-rastreabilidade/modulo-a.md), NEC-A03, NEC-A08 e lacunas (linhas 11, 16 e 57–59); [requisitos A](../04-requisitos/modulo-a.md), RNF-A03 e cobertura de NEC-A08 (linhas 55 e 92); [requisitos B](../04-requisitos/modulo-b.md), seção 3; [matriz B](../07-rastreabilidade/modulo-b.md), RF-B05 e RNF-B01 a RNF-B04 |
| Critério | Rastreabilidade, consistência |
| Evidência | RNF-A03 cita NEC-A01 e NEC-A03; na matriz o vínculo só aparece em NEC-A01. NEC-A08 permanece parcial com menção genérica ao Módulo B, apesar dos controles compartilhados especificados. A lacuna de RF-A06/UC-A04 ainda diz que B precisa definir o recebimento; RF-B05 e UC-B04 já o representam documentalmente |
| Consequência (média) | A leitura inversa perde uma origem de RNF-A03 e a leitura de dependências não mostra os controles e o recebimento já documentados. Isso dificulta localizar o que está coberto e o que falta alinhar |
| Ação proposta | Completar os vínculos em ambos os sentidos, indicar quais controles de Encalhes dão cobertura parcial a NEC-A08 e separar o recebimento já especificado das pendências de INT-01 |
| Situação final | Aberto |

## 5. Defeitos de consequência baixa

| Código | Localização | Critério | Evidência | Ação proposta | Situação final |
|---|---|---|---|---|---|
| DEF-A09 | [Consolidação MoSCoW](../05-priorizacao-e-conflitos/consolidado.md), linha 44; [requisitos A](../04-requisitos/modulo-a.md), RNF-A06, linha 58 | Consistência | O consolidado ainda cita 10 s para três fotos de 5 MB. O PR #18 corrigiu a especificação para 10 s sem mídia e 60 s com até três fotos de 2 MB a 1 Mbps. A carga máxima representa 48 Mbit, cerca de 48 s de transferência ideal, com 12 s nominais de folga para sobrecarga e confirmação | Atualizar a referência consolidada para o critério vigente e manter o desempenho real como verificação futura. O problema original da meta de 10 s com mídia foi corrigido na especificação | Aberto, restrito à referência consolidada |

## 6. Situação final

Os nove achados desta proposta ficam abertos, aguardando revisão crítica por José Luiz e discussão com o autor do módulo. Nenhuma correção é aplicada nesta entrega. O parecer é sobre consistência e cobertura documental.

Para o item 16, [DEF-B04](auditoria-modulo-b.md#def-b04--encalhe-no-glossário-contradiz-rn-b02) já cobre a terminologia do glossário. DEF-A01 trata do contrato do encaminhamento inicial e se relaciona a DEF-B14, que trata da definição de INT-01 nos dois módulos. O retorno RF-B07/UC-B10 permanece Could e sem contraparte, conforme DEF-B06; isso não bloqueia o fluxo central Must. DEF-A04 toca a proteção compartilhada em DUV04, enquanto DEF-B02 trata de como a equipe de Encalhes registra a sensibilidade. Essas pendências e as definições do glossário precisam de alinhamento em dupla.
