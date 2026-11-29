# Etapa 6 · Módulo B — Casos de uso

> Autor: José Luiz · Revisor: parceiro (Módulo A) · Status: rascunho em revisão

## 1. Diagrama

[Diagrama compartilhado atual](../../diagramas/export/casos-de-uso.png), com os casos provisórios de Encalhes.
A fonte editável é `diagramas/src/casos-de-uso.puml`. O catálogo e as descrições são a entrega do item 11.
A proposta para o PlantUML e o PNG fica para a consolidação em dupla (item 9 do [plano](../../PLANO-DE-PRS.md)).

Decisões de modelagem

- O **Observador** (ENV01) é o papel compartilhado que reporta diretamente e consulta o retorno. A **Coordenação** (ENV-B02) encaminha e trata avisos sem destino. A **Equipe de resposta** (ENV-B01) aceita, avalia e acompanha os casos. A **Instituição de monitoramento** (ENV05) é compartilhada e consulta o resumo quando autorizada (RF-B12). A composição da rede e as permissões seguem em revisão (DUV03, DUV04).
- RNF-B06 restringe a trilha ao perfil autorizado para auditoria. A atribuição desse perfil segue pendente. ENV-B03, ENV04 e ENV06 têm participação em aberto em Encalhes. SIMBA e PMP ficam fora das associações de integração técnica (DEC-B04, RES-B02).
- **UC-B01** conserva o reporte de encalhe, entendido como aviso direto de suspeita. O Observador é seu ator no catálogo. **UC-B02** conserva o acompanhamento pela equipe responsável. Em **UC-B06**, a equipe libera o retorno, e o notificante usa o comprovante para consultar apenas o próprio aviso (RN-B07).
- **INT-01.** UC-A04 estende UC-A01 quando o Observador informa animal em terra (DEC-A08, RF-A06, RN-A07). RF-A06 e RF-B05 são Must. No fluxo de sucesso de UC-A04, o recebimento é obrigatório. A direção atual do `«include»` parte de UC-A04 para o comportamento incluído. O alvo UC-B01, porém, representa um aviso direto com dados mínimos e comprovante próprios. A proposta é incluir **UC-B04**, que recebe a suspeita com ID de origem e dados autorizados e evita duplicar o caso ao reenviar o mesmo ID (DEC-B07, RF-B05, RN-B02, CON-B02). O Observador participa via UC-A04. O repasse segue pendente de alinhamento.
- **UC-B08** e **UC-B09** representam RF-B08 e RF-B12 (Should). **UC-B10** representa RF-B07 (Could), condicionado a avaliação como avistamento, acordo de INT-01 e aceite do destino para registrar o encaminhamento (RN-B06, RN-B08). A triagem e o encerramento regular são completos sem essas opções. A proposta usa associações com os atores e o `«include»` da entrega, mantendo o `«extend»` de Avistamentos. A ordem das atividades fica nos fluxos textuais.

## 2. Catálogo de casos de uso

| UC | Nome | Atores | Requisitos | Regras |
|---|---|---|---|---|
| UC-B01 | Reportar encalhe | Observador | RF-B01, RF-B02 | RN-B01, RN-B02 |
| UC-B02 | Acompanhar caso | Equipe de resposta | RF-B09 | RN-B03, RN-B04 |
| UC-B03 | Encaminhar e assumir aviso | Coordenação, Equipe de resposta | RF-B03, RF-B04 | RN-B03, RN-B04 |
| UC-B04 | Receber encaminhamento de Avistamentos | Observador (via UC-A04) | RF-B05 | RN-A07, RN-B02, RN-B06 |
| UC-B05 | Realizar triagem de ocorrência | Equipe de resposta | RF-B06 | RN-B02, RN-B04, RN-B06, RN-B07 |
| UC-B06 | Liberar e consultar retorno do aviso | Observador, Equipe de resposta | RF-B11 | RN-B05 (quando houver vínculo), RN-B07 |
| UC-B07 | Encerrar caso | Equipe de resposta | RF-B10 | RN-B04, RN-B08 |
| UC-B08 | Vincular avisos duplicados | Equipe de resposta | RF-B08 | RN-B05 |
| UC-B09 | Consultar resumo operacional | Coordenação, Instituição de monitoramento (perfis autorizados) | RF-B12 | RN-B07, RN-B09 |
| UC-B10 | Propor retorno a Avistamentos | Equipe de resposta | RF-B07 | RN-B06, RN-B08 |

Em UC-B03, a coordenação encaminha e registra tentativas de repasse. A equipe destinatária consulta os avisos e registra o aceite. A coordenação responde até o primeiro aceite. Nos repasses seguintes, a equipe anterior permanece responsável até o novo aceite (RN-B03).

Os RNF são transversais. RNF-B01 a RNF-B04 protegem a autenticação, o comprovante e os dados nas consultas e no repasse. RNF-B05 e RNF-B06 regem os registros de alteração e a preservação do relato.

## 3. Descrição textual: UC-B01 Reportar encalhe

| Campo | Conteúdo |
|---|---|
| Objetivo | Comunicar uma suspeita de encalhe com os dados disponíveis e obter um meio protegido de acompanhar o aviso |
| Ator principal | Observador |
| Pré-condições | Aviso direto de uma suspeita. Cadastro e contato são opcionais para o envio |
| Pós-condições (sucesso) | Aviso com ID único e situação “recebido”. A data e a hora do recebimento são registradas, e o Observador obtém comprovante individual distinto do ID |
| Requisitos relacionados | RF-B01, RF-B02, RN-B01, RN-B02, RNF-B01, RNF-B02, RNF-B04 |

### Fluxo principal
1. O Observador inicia o reporte direto de suspeita de encalhe, sem precisar de cadastro nem indicar a instituição responsável.
2. O sistema indica os dados mínimos e os opcionais (RN-B01).
3. O Observador informa uma indicação de local e uma descrição ou condição aparente do animal.
4. O Observador informa, se disponíveis, o horário observado, o grupo ou a espécie, as coordenadas, os riscos no entorno, o contato e a mídia.
5. O Observador confirma o envio.
6. O sistema verifica os dois dados mínimos e cria o aviso com situação “recebido” (RF-B01). Registra a data e a hora do recebimento e mantém os dados informados vinculados ao relato (RF-B02).
7. O sistema confirma o recebimento e entrega um comprovante individual, imprevisível e reservado, distinto do ID, para consulta em UC-B06 (RNF-B01).

### Fluxos alternativos
- **3a.** Sem coordenadas exatas, o Observador informa uma referência aproximada do local.
- **4a.** Horário da observação desconhecido. O sistema registra essa condição e mantém a data e a hora do recebimento.
- **4b.** Sem foto, espécie identificada ou contato. O envio prossegue com os dados mínimos.

### Fluxos de exceção
- **6e.** Falta a indicação do local, ou faltam tanto a descrição como a condição observada. O sistema indica o que falta e recusa o envio sem criar aviso nem emitir comprovante.

### Resultado esperado
Suspeita registrada com origem e dados disponíveis para encaminhamento. O comprovante permite consultar apenas o retorno liberado para esse aviso.

## 4. Descrição textual: UC-B05 Realizar triagem de ocorrência

| Campo | Conteúdo |
|---|---|
| Objetivo | Avaliar a suspeita, justificar a classificação e manter a avaliação distinguível do relato inicial |
| Ator principal | Equipe de resposta |
| Pré-condições | Equipe autenticada e autorizada para o caso, com aceite registrado em UC-B03 (RN-B02, RN-B04) |
| Pós-condições (sucesso) | Avaliação justificada registrada no caso em triagem. O relato inicial, a origem e o histórico permanecem disponíveis aos perfis autorizados |
| Requisitos relacionados | RF-B03, RF-B06, RF-B09, RN-B02, RN-B03, RN-B04, RN-B06, RN-B07, RNF-B01, RNF-B02, RNF-B03, RNF-B05, RNF-B06 |

### Fluxo principal
1. A equipe localiza um caso que assumiu pela consulta básica, disponível sem RF-B12.
2. O sistema confere as permissões e exibe os dados autorizados e a origem do relato. A posição precisa fica restrita aos perfis autorizados, inclusive antes da avaliação de sensibilidade.
3. A equipe inicia a avaliação. O sistema muda a situação para “em triagem” (RN-B04).
4. A equipe avalia os dados disponíveis e registra, com justificativa, encalhe, não encalhe ou avaliação inconclusiva (RF-B06).
5. O sistema guarda a avaliação separadamente do relato inicial e registra autoria, data, hora e alterações na trilha (RNF-B05, RNF-B06).

### Fluxos alternativos
- **4a.** Dados insuficientes. A equipe registra avaliação inconclusiva e, se houver contato, pode pedir complemento. O pedido e o complemento recebido ficam associados ao relato. O caso pode permanecer em triagem.
- **4b.** A avaliação indica não encalhe. A equipe registra o motivo e pode seguir o encerramento regular em UC-B07 quando não houver providências pendentes, independentemente de RF-B07 (RN-B08).
- **4c.** A equipe identifica um avistamento na avaliação de não encalhe. Pode propor o retorno em UC-B10 se RF-B07 estiver na versão e INT-01 estiver alinhada. Encalhes mantém a responsabilidade até o aceite. Em caso de recusa, a equipe registra o motivo e pode seguir o encerramento regular (RN-B08).
- **5a.** Outra equipe precisa assumir o caso. A coordenação registra o repasse em UC-B03, e a equipe atual mantém a responsabilidade até o novo aceite (RN-B03).

### Fluxos de exceção
- **1e.** Caso ainda sem aceite. A triagem só começa após a equipe assumir em UC-B03.
- **2e.** A equipe não tem permissão para o caso. O sistema recusa a consulta e não exibe dados restritos.

### Resultado esperado
Avaliação técnica registrada, com justificativa e relato inicial preservado. Conforme o resultado, o caso pode seguir para acompanhamento, repasse ou encerramento pelas condições das respectivas regras.
