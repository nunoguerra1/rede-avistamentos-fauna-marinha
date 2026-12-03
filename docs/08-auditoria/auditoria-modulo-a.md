# Etapa 8 · Auditoria do Módulo A (Avistamentos)

> Auditor: José Luiz · Autor do módulo auditado: Nuno Guerra · Status: concluída; situação final registrada após a resposta do autor
> A pré-auditoria foi preparada com apoio de IA. O auditor conferiu cada evidência nos arquivos do repositório antes de registrá-la.

## 1. Método

Foram lidos os arquivos do Módulo A das etapas 2 a 7 e o diagrama integrado, aplicando os [critérios](criterios.md)
e a escala de consequência. Cada defeito traz localização, critério, evidência, consequência e ação proposta.

Limite de independência: os artefatos auditados foram redigidos com apoio da mesma ferramenta de IA que preparou esta
pré-auditoria. A conferência independente nos arquivos é do auditor.

## 2. Resultado da revisão por artefato

| Artefato | Resultado | Defeitos |
|---|---|---|
| Etapa 2 (`docs/02-.../modulo-a.md`) | Atende: separa fato e hipótese, declara a limitação da elicitação documental e não registra entrevista inexistente; achados com fonte | — |
| Etapa 3 (`docs/03-.../modulo-a.md`) | Atende em parte: necessidades escritas sem solução, com origem e nível de evidência; restrições, dúvidas e conflitos declarados | DEF-A12 |
| Etapa 4 (`docs/04-.../modulo-a.md`) | Atende em parte: cada RF e RN tem origem e critério; os RNF trazem justificativa do valor; há cobertura por necessidade | DEF-A01 a A08, A10, A13, A15 |
| Etapa 5 (`docs/05-.../modulo-a.md`) | Atende: critérios explícitos e todos os requisitos priorizados com justificativa | DEF-A14 |
| Etapa 6 (`docs/06-.../modulo-a.md` e diagrama) | Atende em parte: o catálogo cobre RF-A01 a RF-A19; há duas descrições completas (UC-A01 e UC-A07) | DEF-A06, A09, A11 |
| Etapa 7 (`docs/07-.../modulo-a.md`) | Atende: matriz por necessidade e por RF; verificações e lacunas declaradas | — |

## 3. Resumo dos defeitos

| Código | Título | Critério | Consequência |
|---|---|---|---|
| DEF-A01 | RN-A01 contradiz RF-A06 e RN-A07 quanto ao status do registro | Consistência | Média |
| DEF-A02 | "Perfil autorizado" não definido (RF-A19, RN-A10) | Clareza, verificabilidade | Média |
| DEF-A03 | RF-A15 exporta "condição", campo que o Módulo A não registra | Consistência | Média |
| DEF-A04 | Sem catálogo de espécies, apesar de validar, filtrar e aceitar nome popular e científico | Completude | Média |
| DEF-A05 | Efeito de "unir" duplicados e valor de duplicidade indefinidos (RF-A13) | Completude, verificabilidade | Média |
| DEF-A06 | "Qualquer usuário" consulta registros, mas o diagrama não tem esse ator | Clareza, correção dos modelos | Média |
| DEF-A07 | RF-A06 não define quais dados, inclusive do observador, seguem ao Módulo B | Completude | Média |
| DEF-A08 | Critério do RNF-A06 inviável (3 fotos de 5 MB em 10 s a 1 Mbps) | Verificabilidade | Média |
| DEF-A09 a A15 | Ver seção 5 | Vários | Baixa |

## 4. Defeitos de consequência média

### DEF-A01 · RN-A01 contradiz RF-A06 e RN-A07 quanto ao status do registro

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RN-A01, RF-A06, RN-A07); etapa 6 (UC-A01, fluxo 4b) |
| Critério | Consistência |
| Evidência | RN-A01: "Todo registro nasce com status 'pendente de validação'". RF-A06: o registro marcado "animal na areia" "não entra na fila de validação de avistamentos e é entregue ao Módulo B". UC-A01, 4b: "o registro não segue para a validação de avistamento" |
| Consequência | Não está definido qual status o registro de animal em terra recebe, nem se ele chega a existir como registro de Avistamentos. Dificulta verificar RF-A06, RN-A01 e o fluxo da interface com Encalhes |
| Ação proposta | Definir um status ("encaminhado ao Módulo B") ou ressalvar RN-A01 para esse caso |
| Situação final | Corrigido (RN-A01 e RF-A06) |

### DEF-A02 · "Perfil autorizado" não definido

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A19, RN-A10) |
| Critério | Clareza; verificabilidade |
| Evidência | RF-A19: "reduzir a precisão da localização exibida a usuários sem perfil autorizado". RN-A10: "usuários sem perfil autorizado". Nenhum RF, RN ou DEC define quais perfis têm acesso à localização precisa. A seção 6 diz que a segurança e a privacidade serão detalhadas no Módulo B, e o Módulo B mantém a questão em aberto (DUV04) |
| Consequência | O critério de aceitação de RF-A19 não pode ser testado, pois o que cada perfil vê não está especificado. A decisão fica sem dono entre os módulos |
| Ação proposta | Listar os perfis (validador, administrador, instituição de monitoramento) e o que cada um acessa, alinhando com RNF-B02 e RNF-B03 |
| Situação final | Pendente: perfis definidos em RN-A10; falta alinhar com RNF-B03 do Módulo B |

### DEF-A03 · RF-A15 exporta "condição", campo que o Módulo A não registra

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A15, RF-A02) |
| Critério | Consistência |
| Evidência | RF-A15: "exportar registros validados em formato tabular com local, data, espécie, quantidade e condição". RF-A02 define como campos opcionais "espécie, quantidade aproximada de animais, comportamento observado e descrição livre". Nenhum requisito registra "condição" do animal |
| Consequência | A coluna "condição" não tem origem, e o critério de aceitação ("as colunas listadas") não é verificável |
| Ação proposta | Remover "condição" da exportação, ou criar o campo em RF-A02 e tratar sua relação com o Módulo B |
| Situação final | Corrigido (RF-A15) |

### DEF-A04 · Sem catálogo de espécies

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A02, RF-A11, RF-A14, RNF-A03) |
| Critério | Completude |
| Evidência | RNF-A03: "o campo de espécie deve aceitar nome popular e científico" (verificação: "cadastro de uma espécie pelos dois tipos de nome"). RF-A11 registra "espécie confirmada" e RF-A14 filtra por espécie. Nenhum requisito define lista de espécies, sinônimos ou quem a mantém |
| Consequência | Sem vocabulário controlado, o filtro por espécie e a validação dependem de texto livre, e a verificação de RNF-A03 fica indefinida |
| Ação proposta | Criar requisito do catálogo (com nomes popular e científico) e do responsável por mantê-lo, por exemplo o administrador |
| Situação final | Aceito com justificativa: espécie em texto livre, catálogo como trabalho futuro (RNF-A03, RF-A11) |

### DEF-A05 · Efeito de "unir" duplicados e valor de duplicidade indefinidos

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A13); etapa 6 (UC-A07, fluxo 6c) |
| Critério | Completude; verificabilidade |
| Evidência | RF-A13: "o validador decide unir ou manter". UC-A07, 6c: "decide unir ou manter os registros". Não há requisito que diga o que acontece com os dois registros ao unir (autoria, mídia, contagem). RF-A13: "A distância é parâmetro configurável, com valor inicial a definir (DUV07)" |
| Consequência | Não é possível verificar a unificação nem o alerta de duplicidade, e a preservação de autoria e dados dos observadores não está garantida |
| Ação proposta | Definir o efeito da união, preservando os relatos originais (como o Módulo B faz em RF-B08), e propor um valor inicial de distância e intervalo, com justificativa |
| Situação final | Corrigido: RF-A13 retirado desta versão (Won't have this time) |

### DEF-A06 · "Qualquer usuário" consulta registros, mas o diagrama não tem esse ator

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A14, RN-A09); etapa 6 (UC-A05); diagrama |
| Critério | Clareza; correção dos modelos |
| Evidência | RF-A14: "permitir a qualquer usuário consultar registros". RN-A09: "não aparecem na consulta pública". Só RF-A07 exige cadastro, e para registrar. Em `casos-de-uso.puml`, UC-A05 se liga a Observador, Validador, Administrador e Instituição de monitoramento. Não há ator para quem consulta sem cadastro |
| Consequência | Fica ambíguo se a consulta é aberta a visitantes sem cadastro, e, se for, o modelo omite um ator |
| Ação proposta | Decidir se a consulta é pública, ajustando RF-A14 ("usuário autenticado" ou "visitante") e, se for pública, incluindo o ator no diagrama |
| Situação final | Corrigido: consulta exige autenticação (RF-A14, RN-A08, RN-A09) |

### DEF-A07 · RF-A06 não define quais dados seguem ao Módulo B

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-A06, RF-A07, RN-A09); etapa 4 do Módulo B (RF-B05) |
| Critério | Completude |
| Evidência | RF-A06: o registro "é entregue ao Módulo B com os dados informados". RF-B05 recebe "os dados do relato autorizados para o repasse". RN-A09 oculta nome e e-mail do observador na consulta pública, mas nada diz se esses dados acompanham o repasse |
| Consequência | Fica aberto se a identificação do observador, exigida em RF-A07, é repassada e a quem. Isso afeta a privacidade (RN-A09) e o retorno ao notificante em B |
| Ação proposta | Listar os campos que acompanham o encaminhamento e as permissões de acesso a eles, alinhando com RF-B05 e RNF-B02 |
| Situação final | Pendente: campos listados em RF-A06; falta confirmar com RF-B05 e RNF-B02 |

### DEF-A08 · Critério do RNF-A06 inviável

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RNF-A06) |
| Critério | Verificabilidade |
| Evidência | RNF-A06: "O envio de um registro com até 3 fotos de 5 MB deve confirmar o recebimento em até 10 segundos em conexão de 1 Mbps". Três fotos de 5 MB somam 120 Mbit, ou ao menos 120 s a 1 Mbps. O problema já foi apontado no Módulo B (etapa 4, seção 3) |
| Consequência | O critério não pode ser atendido, então o teste sempre falharia. O valor foi escolhido sem conferir a conta |
| Ação proposta | Reformular o limite de tempo ou o tamanho dos arquivos. Existe uma correção proposta no PR 13 |
| Situação final | Corrigido (RNF-A06) |

## 5. Defeitos de consequência baixa

| Código | Localização | Critério | Evidência | Ação proposta | Situação final |
|---|---|---|---|---|---|
| DEF-A09 | Etapa 4 (RF-A08, RF-A09); etapa 6 (UC-A09) | Clareza; consistência | RF-A09 diz que o sistema "deverá informar ao observador o resultado" e exige "até 1 minuto". Não há canal (aviso na tela, e-mail) nem justificativa para o tempo, e DUV08 (prazo aceitável do retorno) segue aberta. UC-A09 "Acompanhar resultado" descreve o observador buscando o resultado, o que difere de o sistema informar | Definir o canal, justificar o prazo e alinhar RF-A09 e UC-A09 | Corrigido (RF-A09) |
| DEF-A10 | Etapa 4 (RF-A05); etapa 6 (UC-A01, fluxo 9a) | Clareza | RF-A05 e o fluxo 9a reaproveitam o "local de partida", dado que não consta em RF-A01 nem em RF-A04, que registram o local do avistamento | Definir o campo "local de partida" e sua relação com o local do avistamento | Corrigido (RF-A05, UC-A01) |
| DEF-A11 | Etapa 6 (UC-A01, fluxo 1e; UC-A07, fluxo 6d); diagrama | Correção dos modelos | O fluxo 1e leva ao UC-A02, e o 6d "executa UC-A13", mas o diagrama não relaciona UC-A01 a UC-A02 nem UC-A07 a UC-A13 | Modelar com «include» ou «extend», ou explicar a convenção | Corrigido (UC-A01 fluxo 1e; extend UC-A13 → UC-A07) |
| DEF-A12 | Etapa 3 (NEC-A05, NEC-A11) | Rastreabilidade; verificabilidade | NEC-A05 cita como origem "pergunta 7 do T2", técnica não aplicada (D02). NEC-A11 tem nível DOC, mas ACH03 apenas "recomenda levantar indicadores demográficos", e a necessidade de avaliar o engajamento é inferência da equipe | Retirar T2 da origem de NEC-A05 e rebaixar NEC-A11 para INF | Corrigido (NEC-A05, NEC-A11) |
| DEF-A13 | Etapa 4 (RNF-A04, RNF-A05) | Rastreabilidade; verificabilidade | RNF-A04 usa o nível AA do WCAG 2.1 sem referência no catálogo. RNF-A05 justifica 50.000 registros por ser "ordem de grandeza maior que as 2.022 avistagens de um período", referência sem período definido | Incluir a referência do WCAG e reformular a justificativa do volume | Corrigido (RNF-A04, RNF-A05, RA5) |
| DEF-A14 | Etapa 5 (seção 4, tabela de conflitos) | Clareza; consistência | A coluna "Decisão" não indica se foi confirmada, mas a etapa 4 diz que as decisões do módulo dependem de confirmação do parceiro. O Módulo A usa três níveis de MoSCoW, e o Módulo B, quatro (inclui "Won't have this time") | Indicar "Proposta pendente de confirmação" e padronizar o método entre módulos | Corrigido (etapa 5 e consolidado) |
| DEF-A15 | Etapa 3 (RES-A03); etapa 4 | Completude (a avaliar) | RES-A03 cita a LGPD, mas nenhum requisito trata da correção ou da exclusão de dados pelo próprio observador (RF-A17 é só moderação do administrador) | Avaliar a necessidade e, se aplicável, criar requisito. Se não for, justificar a exclusão | Aceito com justificativa (limitação na etapa 4) |

## 6. Situação final

O autor do Módulo A respondeu a todos os defeitos. As decisões e justificativas estão no
[registro de correções](registro-de-correcoes.md).

| Situação | Defeitos |
|---|---|
| Corrigido | DEF-A01, A03, A05, A06, A08, A09, A10, A11, A12, A13, A14 |
| Aceito com justificativa | DEF-A04, A15 |
| Pendente (depende de alinhamento com o Módulo B) | DEF-A02, A07 |
