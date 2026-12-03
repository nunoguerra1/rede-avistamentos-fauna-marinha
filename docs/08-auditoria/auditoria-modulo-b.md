# Etapa 8 · Auditoria do Módulo B (Encalhes)

> Auditor: Nuno Guerra · Autor do módulo auditado: José Luiz · Status: concluída; sem resposta do autor no prazo

## 1. Método

Foram lidos os arquivos do Módulo B das etapas 2 a 6, o glossário e o código-fonte do diagrama integrado
(`diagramas/src/casos-de-uso.puml`), aplicando os [critérios](criterios.md). Cada defeito traz localização,
critério, evidência, consequência e ação proposta. A auditoria de apoio usou ferramenta de IA (ver `docs/09-uso-de-ia.md`);
cada evidência foi conferida nos arquivos pelo auditor.

Fora do escopo desta auditoria: a rastreabilidade do Módulo B (etapa 7). Ela não existia quando a auditoria foi feita e foi
criada depois (PR #19). Não houve prazo para auditá-la, o que fica registrado como limitação.

## 2. Resultado da revisão por artefato

| Artefato | Resultado | Defeitos |
|---|---|---|
| Etapa 2 (`docs/02-.../modulo-b.md`) | Atende: separa fato, inferência e hipótese; declara limitações e as falhas de acesso às fontes; não registra entrevista nem resposta inexistente (T2 e T3 como não aplicadas) | DEF-B11 |
| Etapa 3 (`docs/03-.../modulo-b.md`) | Atende: necessidades escritas sem solução, com origem e nível de evidência; conflitos e dúvidas declarados | DEF-B05, DEF-B12, DEF-B14 |
| Etapa 4 (`docs/04-.../modulo-b.md`) | Atende em parte: cada RF tem origem e critério de aceitação verificável; os RNF trazem critério e justificativa; há cobertura por necessidade | DEF-B01, B02, B03, B07, B08, B09, B10 |
| Etapa 5 (`docs/05-.../modulo-b.md`) | Atende: critérios explícitos; todos os RF, RNF e RN priorizados com justificativa | DEF-B15 |
| Etapa 6 (`docs/06-.../modulo-b.md` e diagrama) | Atende em parte: o catálogo cobre RF-B01 a RF-B12; as associações do catálogo coincidem com o diagrama; há duas descrições completas (UC-B01 e UC-B05) | DEF-B06, DEF-B13 |
| Glossário (compartilhado) | Não atende o critério de consistência | DEF-B04 |
| Etapa 7 (`docs/07-.../modulo-b.md`) | Não auditada: criada depois desta auditoria (PR #19); limitação por prazo | — |

## 3. Resumo dos defeitos

| Código | Título | Critério | Consequência |
|---|---|---|---|
| DEF-B01 | Consulta básica de avisos e casos sem requisito próprio | Completude, rastreabilidade | Alta |
| DEF-B02 | Avaliação de sensibilidade sem requisito funcional | Completude, rastreabilidade | Alta |
| DEF-B03 | Equipes, cobertura e perfis sem requisito de gestão | Completude | Média |
| DEF-B04 | "Encalhe" no glossário contradiz RN-B02 | Consistência | Média |
| DEF-B05 | Evidência DOC de NEC-B03 apoiada em fonte que não pôde ser reaberta | Rastreabilidade, verificabilidade | Média |
| DEF-B06 | Retorno a Avistamentos (RF-B07, UC-B10) sem contraparte no Módulo A | Correção dos modelos, completude | Média |
| DEF-B07 | Critérios de RNF-B01 com limite indefinido e termo não mensurável | Verificabilidade | Média |
| DEF-B08 a B15 | Ver seção 5 | Vários | Baixa |

## 4. Defeitos de consequência alta ou média

### DEF-B01 · Consulta básica de avisos e casos sem requisito próprio

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-B03, RF-B09, RF-B12); etapa 6 (UC-B05, fluxo principal, passo 1) |
| Critério | Completude; rastreabilidade |
| Evidência | RF-B03 e RF-B09 trazem, no critério de aceitação, "Com RF-B12 indisponível, a coordenação autorizada consegue localizar e consultar os avisos a encaminhar" (e o equivalente para a equipe). UC-B05, passo 1: "pela consulta básica, disponível sem RF-B12". Nenhum RF ou UC descreve essa consulta. RF-B12 é a consulta operacional com resumo, priorizada como Should |
| Consequência (alta) | Requisitos Must (RF-B03, RF-B06, RF-B09) dependem de uma capacidade que existe só dentro de critérios de aceitação, sem identificador, prioridade nem caso de uso. Não é rastreável nem testável isoladamente. RF-B03 ainda reúne vários comportamentos (listar equipes, registrar encaminhamento e aceite, consultar avisos, recusar acesso), o que dificulta a verificação |
| Ação proposta | Criar um RF Must para localizar e consultar avisos e casos conforme o perfil, ligado a um caso de uso. Deixar RF-B12 apenas para o resumo operacional. Dividir RF-B03 |
| Situação final | Aberto |

### DEF-B02 · Avaliação de sensibilidade sem requisito funcional

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RN-B07, RNF-B03, seção 5 de cobertura); etapa 3 (NEC-B09) |
| Critério | Completude; rastreabilidade |
| Evidência | RN-B07: "A equipe responsável avalia a sensibilidade". A verificação de RNF-B03 usa "um sensível e outro ainda sem avaliação". Entre RF-B01 e RF-B12 nenhum registra ou altera a sensibilidade de um caso. A cobertura de NEC-B09 cita RF-B11, RF-B12, regras e RNF. No Módulo A essa função existe como RF-A19 |
| Consequência (alta) | O controle de localização (RN-B07, RNF-B03) depende de um estado "sensível" ou "sem avaliação" que nenhum requisito cria ou altera. Não há como testar o RNF-B03 nem implementar a RN-B07 |
| Ação proposta | Criar RF (ou declarar o reuso de RF-A19 com a equipe de resposta como ator), definir o estado inicial "sem avaliação" e ligar a um caso de uso ou fluxo |
| Situação final | Aberto |

### DEF-B03 · Equipes, cobertura e perfis sem requisito de gestão

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-B03, RN-B03, RES-B05 na etapa 3) |
| Critério | Completude |
| Evidência | RF-B03: "apresentar à coordenação as equipes compatíveis com o trecho e o grupo informado". RN-B03: "Sem equipe apta...". Nenhum RF cadastra equipes, trechos, grupos atendidos ou os perfis (coordenação, equipe, auditoria). O Módulo A tem RF-A16 para validadores e instituições |
| Consequência (média) | A listagem de equipes compatíveis e a recusa por permissão (RNF-B01 a RNF-B03) pressupõem dados e perfis que nenhum requisito gerencia. Os critérios de aceitação ficam não testáveis sem esses dados |
| Ação proposta | Criar RF de gestão de equipes, cobertura e perfis, ou registrar como premissa explícita com responsável (por exemplo, o administrador, via RF-A16) |
| Situação final | Aberto |

### DEF-B04 · "Encalhe" no glossário contradiz RN-B02

| Campo | Conteúdo |
|---|---|
| Localização | `docs/glossario.md` (verbetes Encalhe e Avistamento); etapa 4 (RN-B02, RF-B06) |
| Critério | Consistência |
| Evidência | Glossário: Encalhe é "animal marinho, vivo ou morto, encontrado na praia ou em área costeira"; Avistamento segue "(a definir com a dupla se inclui animais na areia)". RN-B02: "Animal em terra, sozinho, não confirma encalhe". RF-B06 prevê a classificação "não encalhe" |
| Consequência (média) | Duas definições incompatíveis do mesmo termo. Afeta também RN-A07 (Módulo A) e a interface INT-01. Artefato compartilhado: correção conjunta |
| Ação proposta | Distinguir "suspeita de encalhe" (aviso) de "encalhe" (confirmado pela equipe), fechar a definição de avistamento e atualizar glossário e RN-A07 |
| Situação final | Aberto |

### DEF-B05 · Evidência DOC de NEC-B03 apoiada em fonte que não pôde ser reaberta

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 3 (NEC-B03); etapa 2, seção 8 |
| Critério | Rastreabilidade; verificabilidade |
| Evidência | NEC-B03 é a única necessidade com nível DOC, com origem "ACH-B02, RB1 (trecho indexado)". A etapa 2, seção 8, informa que RB1 retornou HTTP 404 e que só foram conferidos trechos indexados |
| Consequência (média) | O nível mais forte de evidência do módulo depende de uma fonte cuja leitura direta falhou. A limitação está declarada, mas o nível DOC pode estar superestimado |
| Ação proposta | Localizar versão arquivada ou fonte oficial alternativa que sustente o mesmo achado, ou rebaixar NEC-B03 para INF até a conferência |
| Situação final | Aberto |

### DEF-B06 · Retorno a Avistamentos (RF-B07, UC-B10) sem contraparte no Módulo A

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RF-B07, seção 6); etapa 6 (UC-B10); `casos-de-uso.puml` |
| Critério | Correção dos modelos; completude |
| Evidência | No diagrama, UC-B10 só se liga à Equipe de resposta, sem relação com caso de uso do Módulo A. A etapa 4, seção 6, diz que é preciso alinhar como Avistamentos "reaproveita o registro de origem ou recebe um registro vinculado". O Módulo A não tem RF nem UC para receber esse retorno |
| Consequência (média) | RF-B07 e UC-B10 não podem ser verificados de ponta a ponta, e o modelo fica incompleto na fronteira entre os módulos. A pendência está registrada, mas sem proposta de contraparte |
| Ação proposta | Decidir em dupla: criar a contraparte em A (RF e UC) ou retirar RF-B07 e UC-B10 desta versão (Won't have this time) e registrar como trabalho futuro |
| Situação final | Aberto |

### DEF-B07 · Critérios de RNF-B01 com limite indefinido e termo não mensurável

| Campo | Conteúdo |
|---|---|
| Localização | Etapa 4 (RNF-B01 e seção 6) |
| Critério | Verificabilidade; clareza |
| Evidência | O critério manda repetir tentativas inválidas "até o limite definido para o teste", e a seção 6 diz "Definir o limite de tentativas inválidas do comprovante". O comprovante deve ser "imprevisível", verificado apenas por "não é sequencial nem deriva de dados públicos" |
| Consequência (média) | O critério é circular (limite não definido) e "imprevisível" não tem medida. O RNF mistura autenticação individual, comprovante e limitação de tentativas |
| Ação proposta | Fixar valor proposto com justificativa (por exemplo, bloqueio após N tentativas inválidas em um intervalo) e definir comprimento e origem aleatória mínimos do comprovante. Separar em requisitos distintos |
| Situação final | Aberto |

## 5. Defeitos de consequência baixa

| Código | Localização | Critério | Evidência | Ação proposta | Situação final |
|---|---|---|---|---|---|
| DEF-B08 | Etapa 4 (RF-B10, RN-B08) | Clareza; verificabilidade | O encerramento exige caso "sem providências pendentes", mas RF-B09 só registra providências realizadas; não existe conceito de providência pendente | Definir o conceito ou remover a condição | Aberto |
| DEF-B09 | Etapa 4 (RF-B03, RF-B04, RN-B03, RN-B04) | Consistência | "Aguarda aceite", "sem equipe definida" e "pendente de destino" não estão entre as quatro situações de RN-B04 | Declarar como subestados de "recebido" ou ampliar RN-B04 | Aberto |
| DEF-B10 | Etapa 4 (tabela de decisões e fim da seção 1) | Consistência | DEC-B01 a DEC-B03 listam DUV01 a DUV03 em "Resolve", e o mesmo documento afirma "DUV01 a DUV04 seguem em aberto" | Padronizar como "resolvida provisoriamente, a confirmar" | Aberto |
| DEF-B11 | Etapa 2 (seção 5 e seção 6) | Consistência | "Os achados ACH-B01 a ACH-B08 fundamentam o cenário", mas a tabela vai até ACH-B11 | Corrigir a faixa ou explicar o papel de ACH-B09 a B11 | Aberto |
| DEF-B12 | Etapa 3 (NEC-B07) | Rastreabilidade | A origem cita "T2 (pergunta 6), T3 (pergunta 6)", técnicas não aplicadas (D02) | Manter apenas T4 e a hipótese como origem | Aberto |
| DEF-B13 | Etapa 6 (UC-B05, fluxos 4b, 4c e 5a; diagrama) | Correção dos modelos | Os fluxos acionam UC-B07, UC-B10 e UC-B03, mas o diagrama não tem relações entre casos de uso do Módulo B. O Módulo A usa «extend» para o mesmo padrão. A etapa 6 registra a escolha, sem justificar a diferença | Modelar com «extend» ou «include», ou explicar a convenção e confirmar com a professora | Aberto |
| DEF-B14 | Etapa 3 de A e de B | Clareza | INT-01 é definido em dois arquivos, com textos diferentes | Manter uma definição compartilhada e referenciá-la | Aberto |
| DEF-B15 | Etapa 5 (seção 4) | Clareza | A coluna "Decisão" traz "Recomendar (c)", sem indicar se foi decidido | Indicar "Decidido" ou "Proposta pendente de confirmação" | Aberto |

## 6. Situação final

Todos os defeitos continuam **abertos**. O autor do Módulo B (José Luiz) não respondeu à auditoria dentro do prazo da
entrega, e por isso nenhum defeito tem decisão ou correção registrada. Exceção parcial: o DEF-B04 foi resolvido na
correção conjunta do glossário, que passou a ter uma única definição de "Avistamento" e de "Encalhe"; falta apenas o
registro da decisão pelo autor. Os defeitos de consequência alta (DEF-B01 e DEF-B02) estão declarados como limitação
na validação e nas considerações finais.
