# Etapa 4 · Módulo B — Encalhes

> Autor: José Luiz · Revisor: responsável pelo Módulo de Avistamentos · Status: rascunho em revisão

## 1. Decisões que fundamentam a especificação

Propostas do Módulo B para revisão, com base na [análise de necessidades](../03-necessidades/modulo-b.md).
A elicitação adotou análise documental e cenário hipotético (D02), sem confirmação por envolvidos reais. Os IDs
seguem o índice. A adoção conjunta da convenção segue pendente (D03).

| ID | Decisão | Resolve |
|---|---|---|
| DEC-B01 | Adotar cetáceos e tartarugas marinhas como recorte inicial (DEC-A01). Admitir grupo incerto, pois a identificação pode ser incompleta | DUV01, HIP04, ACH-B06, ACH-B07 |
| DEC-B02 | Receber avisos na costa brasileira (DEC-A02). Definir atendimento por trecho e grupo de fauna, conforme a cobertura de cada equipe | DUV02, DUV09, RES-B05, ACH-B07, HIP08 |
| DEC-B03 | Atribuir o repasse à coordenação e a avaliação à equipe autorizada. A autorização de validador em DEC-A03 não basta para a triagem | DUV03, NEC-B04, NEC-B05, ACH-B04 |
| DEC-B04 | Manter o módulo complementar ao SIMBA/PMP, sem integração técnica. Registrar providências e desfechos informados, dentro do escopo da Etapa 1 | D01, DEC-A04, RES-B01 a RES-B03 |
| DEC-B05 | Aceitar aviso direto sem cadastro, com contato opcional, para facilitar o reporte. Usar comprovante individual para o retorno | DUV05, DUV08, NEC-B01, NEC-B07, CON-B04 |
| DEC-B06 | Exigir indicação de local e o que foi observado, para permitir avaliação inicial. Admitir dados aproximados e pedir complementos quando úteis. Mídia é opcional | DUV06, DUV10, NEC-B02, NEC-B03, CON-B01, HIP03 |
| DEC-B07 | Receber de Avistamentos uma suspeita para triagem, com origem e relato preservados. Propor retorno se a classificação for revista e o destino aceitar | INT-01, DEC-A08, NEC-B05, CON-B02, ACH-B11 |
| DEC-B08 | Registrar aceite e situação do caso separadamente, para identificar avisos sem destino. No encerramento, registrar o desfecho ou justificar sua ausência | DUV09, NEC-B04, NEC-B06, HIP08, ACH-B05 |
| DEC-B09 | Vincular duplicatas após avaliação da equipe. Comparar local, horário e descrição, preservando as contribuições individuais | DUV07, NEC-B05, NEC-B08, CON-B05, HIP07 |
| DEC-B10 | Restringir contato e localização sensível por papel e finalidade. Separar o retorno individual do resumo operacional para reduzir a exposição | DUV04, DUV08, NEC-B09, NEC-B10, CON-B03, CON-B04, RES-B04 |

DEC-A03, DEC-A05 e a preferência por mídia de DEC-A06 são específicas do fluxo de Avistamentos. A mídia
opcional pode ser reaproveitada, sem determinar precedência na triagem. DEC-A01 e DEC-A02 orientam o
recorte, que precisa ser complementado pela rede de atendimento. DEC-A04 e DEC-A07 correspondem a D01 e
D03, ainda pendentes em dupla. DEC-A08 depende do acordo sobre INT-01. DUV01 a DUV04 seguem em aberto.

## 2. Requisitos funcionais (RF)

| ID | Descrição | Origem | Critério de aceitação |
|---|---|---|---|
| RF-B01 | O sistema deverá aceitar um aviso direto de suspeita de encalhe sem cadastro e sem exigir que o notificante escolha uma instituição | NEC-B01, NEC-B02, DEC-B05, HIP01 | Dado um aviso conforme RN-B01, o envio sem cadastro ou contato gera ID, situação “recebido” e comprovante individual distinto do ID. Sem indicação de local, ou sem descrição nem condição observada, o sistema indica o que falta e recusa o envio sem criar aviso ou emitir comprovante |
| RF-B02 | O sistema deverá registrar a indicação de local, o momento da observação e a condição aparente ou descrição. Coordenadas, espécie, riscos no entorno, contato e mídia poderão ser acrescentados quando disponíveis | NEC-B02, NEC-B03, DEC-B06, ACH-B02, ACH-B03 | Dado um ponto de referência e uma descrição, o aviso é aceito sem foto, coordenadas, espécie, horário conhecido ou contato. O horário da observação fica como desconhecido. O sistema registra a data e hora do recebimento e vincula os dados opcionais informados ao relato |
| RF-B03 | O sistema deverá apresentar à coordenação as equipes compatíveis com o trecho e o grupo informado, ou aptas à triagem do trecho quando o grupo for incerto, e registrar o encaminhamento e o aceite | NEC-B01, NEC-B04, DEC-B01 a DEC-B03, DEC-B08, ACH-B07 | Dado um aviso de grupo incerto, quando há equipe habilitada para triagem no trecho e a coordenação encaminha, então o caso indica a equipe destinatária e aguarda aceite. Quando a equipe aceita, ela consta como responsável com data do aceite |
| RF-B04 | O sistema deverá permitir à coordenação pedir complemento se houver contato e registrar tentativas de repasse quando a cobertura for insuficiente ou o destino não puder ser definido | NEC-B04, NEC-B06, DEC-B02, DEC-B08, HIP08 | Dado um aviso sem equipe compatível, ele fica visível à coordenação como “sem equipe definida”. Quando houver pedido de complemento ou tentativa de repasse, a ação e seu resultado ficam registrados. A responsabilidade não muda sem aceite |
| RF-B05 | O sistema deverá receber de Avistamentos um aviso de animal em terra como suspeita de encalhe, com ID de origem e os dados do relato autorizados para o repasse | INT-01, RF-A06, RN-A07, DEC-B07, NEC-B05 | Dado o primeiro envio de um ID de Avistamentos, então fica disponível um caso para triagem com origem e dados recebidos. Reenviar o mesmo ID não cria outro caso |
| RF-B06 | O sistema deverá permitir à equipe responsável iniciar a triagem, registrar sua avaliação com justificativa e pedir complemento quando houver contato | NEC-B02, NEC-B03, NEC-B05, DEC-B03, DEC-B06, ACH-B04 | Dado um caso assumido, a avaliação muda a situação para “em triagem”. A equipe registra encalhe, não encalhe (incluindo avistamento, quando couber) ou avaliação inconclusiva, com justificativa e sem alterar o relato inicial. Pedidos e complementos ficam associados ao mesmo relato |
| RF-B07 | O sistema deverá permitir à equipe registrar indicação técnica de avistamento e propor o retorno ao Módulo A, conforme o acordo de INT-01 | INT-01, NEC-B05, CON-B02, DEC-B07 | Dado um retorno solicitado após avaliação de avistamento, a equipe de Encalhes mantém o caso sob sua responsabilidade enquanto aguarda resposta. O aceite permite encerrar por encaminhamento. O resultado fica associado ao relato de origem. Se houver recusa, registra-se o motivo e o caso permanece sob responsabilidade de Encalhes |
| RF-B08 | O sistema deverá permitir à equipe comparar possíveis duplicatas por local, horário e descrição e vincular avisos que se refiram à mesma ocorrência | NEC-B08, NEC-B05, DEC-B09, HIP07, CON-B05 | Dados dois avisos vinculados, os relatos e os comprovantes originais continuam associados aos respectivos avisos, e ambos apontam para o mesmo caso. Se avaliados como distintos, seguem separados |
| RF-B09 | O sistema deverá permitir à equipe responsável registrar providências e atualizar a situação do caso | NEC-B06, DEC-B08, ACH-B05, ACH-B11 | Dado um caso em triagem, quando a equipe inicia o acompanhamento e registra uma providência, então o caso exibe a nova situação e a última providência, com data e responsável |
| RF-B10 | O sistema deverá permitir à equipe responsável encerrar o caso registrando o desfecho e a origem da informação, ou justificando a ausência de um desfecho conhecido | NEC-B06, DEC-B08, ACH-B05 | Dado um caso em triagem ou acompanhamento sem providências pendentes, a equipe pode encerrar ao registrar o desfecho e sua origem ou justificar por que ficou desconhecido. Sem esse registro, o encerramento é recusado. Se o retorno a Avistamentos for recusado, o encerramento segue esses critérios. Encerrar por encaminhamento exige aceite |
| RF-B11 | O sistema deverá permitir à equipe liberar informações de retorno e ao notificante consultar pelo comprovante a situação e as providências liberadas | NEC-B07, NEC-B09, DEC-B05, DEC-B10, CON-B04 | Dados dois avisos vinculados ao mesmo caso, cada comprovante original permite consultar apenas o retorno liberado para seu aviso, sem dados pessoais, posição precisa ou detalhes internos. Comprovante ausente, inválido ou adulterado é recusado sem revelar a existência do aviso |
| RF-B12 | O sistema deverá permitir consulta operacional de casos por trecho, condição aparente e situação, com resumo para os perfis de monitoramento autorizados | NEC-B10, DEC-B10, ACH-B07, ACH-B08 | Dados casos com combinações diferentes, a consulta retorna apenas os casos autorizados que atendem a todos os filtros. O resumo conta cada caso uma vez e omite contatos e posição precisa |

## 3. Requisitos não funcionais (RNF)

As propostas compartilhadas de segurança e privacidade complementam RN-A09, RN-A10 e RF-A19.
Os controles se apoiam em R10 e nos achados da Etapa 2. As verificações propostas usam casos fictícios.

| ID | Categoria | Descrição | Origem | Critério de verificação | Justificativa do valor |
|---|---|---|---|---|---|
| RNF-B01 | Segurança | Compartilhado. Operações restritas devem exigir autenticação com identificação individual, inclusive quando executadas por integrantes da mesma equipe. Em Encalhes, a consulta de RF-B11 usa comprovante individual imprevisível, de uso reservado, com acesso restrito ao aviso e limitação de tentativas inválidas repetidas | NEC-B05, NEC-B09, DUV03, DUV04, ACH-B11, DEC-B05 | Consultar ou alterar a área restrita sem autenticação deve falhar. Atribuir cada alteração à conta que a executou, usando duas contas autorizadas. Conferir que a emissão não é sequencial nem deriva de dados públicos e que o ID do aviso não dá acesso. Conferir que consultas e histórico não expõem o comprovante. Repetir tentativas inválidas até o limite definido para o teste e verificar se novas tentativas inválidas são bloqueadas | Identificar quem atua no caso e proteger o acompanhamento sem cadastro |
| RNF-B02 | Privacidade | Compartilhado. Contatos e detalhes internos só devem ser acessíveis a perfis autorizados para a finalidade e o caso. O compartilhamento entre módulos deve respeitar as mesmas permissões | NEC-B09, RES-B04, DUV04, DEC-B10, R10, ACH-B09, RN-A09 | Consultar um caso como coordenação, equipe responsável, equipe sem acesso ao caso, notificante e instituição. Conferir os campos por papel antes e depois do repasse. O contato fica disponível apenas à coordenação ou equipe autorizada a pedir complemento no caso. Após vincular avisos, usar cada comprovante e conferir que ele não dá acesso aos dados do outro relato | Limitar a circulação de dados pessoais e detalhes da ocorrência |
| RNF-B03 | Privacidade | Compartilhado. Para perfis sem autorização de localização precisa, consultas a casos sensíveis exibem no máximo o município, quando conhecido. Em Encalhes, a mesma proteção se aplica enquanto a sensibilidade estiver pendente. Referências, mídias e demais saídas seguem a mesma restrição | NEC-B09, DUV04, CON-B03, ACH-B10, RN-A10, RF-A19 | Consultar casos com posição precisa e anexos identificáveis, um sensível e outro ainda sem avaliação. Em Encalhes, confirmar que a coordenação ou a equipe com permissão de localização precisa para o caso recebe a informação necessária e que os demais perfis não recebem detalhes além do município, inclusive nos anexos | Preservar a precisão necessária ao atendimento sem divulgá-la indevidamente |
| RNF-B04 | Segurança | Compartilhado. Dados pessoais e localizações precisas devem permanecer protegidos por criptografia na transmissão e no armazenamento, inclusive nas cópias de segurança | NEC-B09, RES-B04, R10, ACH-B09 | Inspecionar a transmissão, o armazenamento e uma cópia de segurança. A leitura direta sem autorização não deve revelar os dados protegidos em texto legível | Reduzir a exposição fora das consultas autorizadas |
| RNF-B05 | Auditabilidade | Encalhes. Registrar caso, autor, data e hora e valores anterior e novo, quando houver, em mudanças de classificação, encaminhamento, aceite, duplicidade, situação e desfecho | NEC-B05, NEC-B06, NEC-B08, ACH-B11, DEC-B07 a DEC-B09 | Executar uma ação de cada tipo e conferir se todas aparecem no histórico do caso na ordem em que ocorreram, com autoria, data, hora e a alteração registrada | Reconstruir a sequência de decisões e repasses |
| RNF-B06 | Integridade | Encalhes. Apenas perfis autorizados para auditoria devem consultar a trilha de auditoria. Alterações usuais de um caso devem preservar os eventos anteriores e o relato original | NEC-B05, NEC-B09, DUV04, ACH-B11, DEC-B09, DEC-B10 | A leitura sem permissão deve falhar. Auditor e equipe não podem editar nem apagar eventos anteriores. Após uma reclassificação, conferir o relato original e o evento anterior. Após vincular avisos, conferir que cada relato original e seu histórico continuam identificáveis | Proteger a trilha e permitir reconstruir o histórico |

RNF-A02, RNF-A04 e RNF-A08 são referências para o reporte em campo. O português do Brasil de
RNF-A03 também se aplica como referência. RNF-A07 e RNF-A09 orientam disponibilidade e cópias de
segurança. Os valores de tempo, carga e volume de Avistamentos requerem avaliação antes da adoção em
Encalhes. Em RNF-A06, o envio de três arquivos de 5 MB a 1 Mbps levaria ao menos 120 segundos, além
da sobrecarga de transmissão, quando a confirmação depende do envio completo. Ponto para a auditoria cruzada.

## 4. Regras de negócio (RN)

As regras abaixo são propostas da especificação. As que dependem de decisões compartilhadas ficam
condicionadas ao alinhamento indicado na seção 6.

| ID | Regra | Origem | Requisitos relacionados |
|---|---|---|---|
| RN-B01 | No aviso direto são obrigatórios uma indicação de local, ainda que aproximada, e uma descrição ou condição observada. O horário da observação pode ficar desconhecido. Espécie, coordenadas, contato e mídia são opcionais. A falta de foto não impede a triagem | NEC-B02, NEC-B03, DEC-B05, DEC-B06 | RF-B01, RF-B02, RF-B06 |
| RN-B02 | Um aviso começa como suspeita. Somente a equipe de resposta autorizada e responsável pelo caso pode registrar classificação técnica, com justificativa. Animal em terra, sozinho, não confirma encalhe | NEC-B05, HIP04, DEC-B03, DEC-B07, INT-01 | RF-B05, RF-B06, RF-B07, RNF-B01, RNF-B05 |
| RN-B03 | A coordenação responde pelo destino até o primeiro aceite. Em repasses posteriores, a equipe que assumiu continua responsável até novo aceite. Grupo incerto pode seguir para triagem no trecho atendido. Sem equipe apta, o aviso permanece pendente de destino | NEC-B04, HIP08, DEC-B01 a DEC-B03, DEC-B08 | RF-B03, RF-B04, RNF-B05 |
| RN-B04 | As situações são recebido, em triagem, em acompanhamento e encerrado. A triagem começa após aceite e início da avaliação. Caso inconclusivo pode seguir em triagem ou em acompanhamento enquanto houver providências. O aceite é registrado à parte | NEC-B04, NEC-B06, DEC-B06, DEC-B08 | RF-B01, RF-B03, RF-B06, RF-B09, RF-B10 |
| RN-B05 | Avisos da mesma ocorrência podem ser vinculados pela equipe. Cada relato mantém seus dados, ID, origem e comprovante. O vínculo não amplia as permissões de acesso de um notificante | NEC-B05, NEC-B08, CON-B05, DEC-B09 | RF-B08, RF-B11, RF-B12, RNF-B02, RNF-B05, RNF-B06 |
| RN-B06 | O relato inicial e a avaliação técnica permanecem distinguíveis. O retorno a Avistamentos depende de aceitação pelo destino e não equivale a validação de avistamento | NEC-B05, CON-B02, DEC-B07, INT-01 | RF-B05 a RF-B07, RNF-B05, RNF-B06 |
| RN-B07 | O retorno se limita ao aviso do comprovante válido. A equipe responsável avalia a sensibilidade. Enquanto essa avaliação estiver pendente em Encalhes, a posição precisa fica restrita à coordenação ou equipe autorizada para o caso. Contatos também dependem de permissão para o caso | NEC-B07, NEC-B09, CON-B03, CON-B04, DEC-B10, DUV04 | RF-B11, RF-B12, RNF-B01, RNF-B02, RNF-B03 |
| RN-B08 | A equipe responsável pode encerrar na triagem ou no acompanhamento quando não houver providências pendentes. Registra o desfecho e sua origem ou justifica por que ficou desconhecido. Avaliação de não encalhe pode ser registrada como desfecho. Só o aceite permite encerrar como encaminhado a Avistamentos | NEC-B06, DEC-B07, DEC-B08, ACH-B05 | RF-B07, RF-B09, RF-B10, RNF-B05 |
| RN-B09 | O módulo se limita a reporte, encaminhamento e acompanhamento, incluindo consulta operacional. Registra somente informações recebidas sobre providências externas. Ficam fora do escopo atividades clínicas, necropsia, laudos, gestão laboratorial, análise científica ou estatística, fins comerciais e integração técnica com o SIMBA | DEC-B04, RES-B01 a RES-B03, NEC-B10 | RF-B01 a RF-B05, RF-B09, RF-B10, RF-B12 |

## 5. Cobertura das necessidades

| Necessidade | Requisitos que a atendem |
|---|---|
| NEC-B01 (INF) | RF-B01, RF-B03, RN-B01. Contemplada na proposta de reporte direto. O destino depende da cobertura |
| NEC-B02 (INF) | RF-B01, RF-B02, RF-B06, RN-B01. Contemplada para ausência de foto, localização aproximada e horário desconhecido. O mínimo útil segue em discussão (DUV10) |
| NEC-B03 (DOC) | RF-B02, RF-B06, RN-B01. Contemplada para dados disponíveis e pedido de complemento |
| NEC-B04 (INF) | RF-B03, RF-B04, RN-B03, RN-B04. Parcial. Cobertura, equipe responsável e destino alternativo dependem de DUV01 a DUV03 e DUV09 |
| NEC-B05 (INF) | RF-B05 a RF-B08, RN-B02, RN-B05, RN-B06, RNF-B05, RNF-B06. Contemplada dentro de Encalhes. A passagem entre módulos depende de INT-01 |
| NEC-B06 (INF) | RF-B04, RF-B09, RF-B10, RN-B04, RN-B08, RNF-B05. Contemplada para situação, providência e desfecho conhecido ou desconhecido |
| NEC-B07 (HIP) | RF-B01, RF-B11, RN-B07, RNF-B01. Parcial. Confirmação no reporte direto e retorno consultável propostos. Forma de retorno para avisos vindos de Avistamentos e prazo útil ainda em aberto (INT-01, DUV08) |
| NEC-B08 (HIP) | RF-B08, RF-B11, RN-B05, RNF-B02, RNF-B05, RNF-B06. Contemplada pela comparação e pelo vínculo feitos pela equipe. Critérios de comparação precisam de confirmação (DUV07) |
| NEC-B09 (INF) | RF-B11, RF-B12, RN-B07, RNF-B01 a RNF-B04, RNF-B06. Parcial. Perfis, marcação de sensibilidade e retenção ainda dependem de alinhamento (DUV04) |
| NEC-B10 (INF) | RF-B12, RN-B07, RN-B09. Contemplada para consulta e resumo operacional. A leitura da cobertura depende da definição dos trechos atendidos |

## 6. Pendências e dependências

- **INT-01.** DEC-A08, RF-A06 e RN-A07 encaminham animal em terra e o retiram da fila de validação de Avistamentos. O [catálogo](../06-casos-de-uso/modulo-a.md) e o [diagrama provisório](../../diagramas/src/casos-de-uso.puml) relacionam UC-A04 a UC-B01 por inclusão e associam a equipe a UC-B01 e UC-B02. Em Encalhes, RF-B05 e RF-B06 propõem receber a suspeita e levar a avaliação à equipe, conforme o cenário T4. Alinhar a distinção entre quem origina o aviso e quem o assume, quais dados acompanham o envio, quem revisa a classificação e como o destino devolve o aceite. O retorno em RF-B07 é uma proposta complementar. Se o retorno for aceito, alinhar como Avistamentos reaproveita o registro de origem ou recebe um registro vinculado, conforme suas condições de entrada e validação. O retorno exige conferir RN-A04, pois Encalhes admite grupo e horário de observação desconhecidos. Se for recusado, o caso permanece com Encalhes e o motivo fica registrado. Alinhar como concluir uma solicitação sem resposta.
- **DUV01 a DUV04 e DUV09.** Confirmar fauna e área, quais equipes assumem cada trecho e o destino alternativo. Sem equipe que aceite, o caso continua sob responsabilidade da coordenação, e eventual encerramento por ela depende de DUV09. Alinhar permissões, critérios de sensibilidade e a proteção enquanto a avaliação estiver pendente, perfis de auditoria e prazo de retenção. A participação de ENV-B03, ENV04 e ENV06 na resposta ainda precisa ser definida.
- **DUV05 a DUV08 e DUV10.** Confirmar as condições do aviso direto, o mínimo útil em campo, quando solicitar complemento, os critérios de comparação de duplicatas e o prazo e conteúdo do retorno. Definir o limite de tentativas inválidas do comprovante. A opção sem cadastro é proposta para Encalhes e não se estende às entradas de Avistamentos.
- **D01 e D03.** Confirmar em dupla o caráter complementar ao SIMBA/PMP e a convenção de identificadores. O reporte não garante atendimento em todos os trechos.
