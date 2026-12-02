# Etapa 4 · Módulo A — Avistamentos

> Autor: Nuno Guera · Revisor: parceiro (Módulo B) · Status: rascunho em revisão

## 1. Decisões que fundamentam a especificação

Decisões do autor do Módulo A em 28/11/2026, a confirmar pelo parceiro na revisão. São escolhas da equipe,
**não necessidades confirmadas** por envolvidos reais.

| ID | Decisão | Resolve |
|---|---|---|
| DEC-A01 | Grupos de fauna do módulo: cetáceos e tartarugas marinhas | DUV01 |
| DEC-A02 | Cobertura: litoral brasileiro, sem restrição por estado | DUV02 |
| DEC-A03 | Validadores: pesquisadores e técnicos cadastrados por instituições parceiras e aprovados por um administrador | DUV03 |
| DEC-A04 | O sistema é complementar ao SIMBA/PMP | D01 |
| DEC-A05 | Registrar exige identificação básica do observador | DUV05 |
| DEC-A06 | Foto e vídeo são opcionais; registros com mídia têm prioridade na fila de validação | DUV06 |
| DEC-A07 | IDs com prefixo de módulo | D03 |
| DEC-A08 | Fluxo INT-01: o observador marca "animal na areia" e o registro é encaminhado ao fluxo de encalhes (Módulo B) | INT-01 |

## 2. Requisitos funcionais (RF)

| ID | Descrição | Origem | Critério de aceitação |
|---|---|---|---|
| RF-A01 | O sistema deverá permitir que um observador cadastrado registre um avistamento informando local, data e hora e grupo de fauna (cetáceo ou tartaruga marinha) | NEC-A01, NEC-A02, NEC-A03 | Dado um observador autenticado, quando informa os três campos e confirma, então o registro é criado com status "pendente de validação" e identificador único |
| RF-A02 | O sistema deverá permitir informar, de forma opcional, espécie, quantidade aproximada de animais, comportamento observado e descrição livre | NEC-A03 | Dado um registro, quando os campos opcionais ficam vazios, então ele é aceito; quando preenchidos, são armazenados e exibidos ao validador |
| RF-A03 | O sistema deverá permitir anexar fotos e vídeos a um registro, de forma opcional | NEC-A03, DEC-A06 | Dado um registro com mídia, então ele é marcado como "com evidência visual" |
| RF-A04 | O sistema deverá permitir indicar o local do avistamento por ponto no mapa, coordenadas ou município e praia | NEC-A02, NEC-A06 | Dado cada uma das três formas, então o local é armazenado e o município e a praia ficam disponíveis para consulta |
| RF-A05 | O sistema deverá permitir criar novos registros de uma mesma saída reaproveitando os dados comuns (data, local de partida e observador) | NEC-A07 | Dado um registro existente, quando o usuário inicia um novo a partir dele, então data, local de partida e observador vêm preenchidos e os demais campos ficam em branco |
| RF-A06 | O sistema deverá permitir ao observador marcar que o animal está em terra e, nesse caso, encaminhar o registro ao fluxo de encalhes | INT-01, DEC-A08 | Dado um registro marcado como "animal na areia", então ele não entra na fila de validação de avistamentos e é entregue ao Módulo B com os dados informados |
| RF-A07 | O sistema deverá exigir cadastro do observador com nome, e-mail e tipo (morador, turista, operador de turismo, voluntário) | NEC-A11, DEC-A05 | Dado um usuário sem cadastro, quando tenta registrar, então a operação é recusada e ele é levado ao cadastro; o tipo fica armazenado |
| RF-A08 | O sistema deverá confirmar ao observador o recebimento do registro, informando o identificador | NEC-A05 | Dado um registro criado, então o observador visualiza a confirmação com o identificador |
| RF-A09 | O sistema deverá informar ao observador o resultado da validação: espécie confirmada ou motivo da rejeição | NEC-A05 | Dado um registro validado ou rejeitado, então o observador recebe o resultado em até 1 minuto após a decisão |
| RF-A10 | O sistema deverá permitir ao validador consultar a fila de registros pendentes, com os registros com mídia antes dos demais | NEC-A03, NEC-A04, DEC-A06 | Dada uma fila com registros com e sem mídia, então os com mídia aparecem primeiro e, dentro de cada grupo, os mais antigos primeiro |
| RF-A11 | O sistema deverá permitir ao validador marcar um registro como validado (com espécie confirmada), rejeitado (com motivo) ou "necessita mais informação" | NEC-A03, NEC-A04 | Dada uma decisão, então o status muda e ficam registrados validador, data e hora |
| RF-A12 | O sistema deverá permitir ao validador solicitar informação adicional e ao observador responder, complementando o mesmo registro | NEC-A03 | Dado um registro "necessita mais informação", quando o observador responde, então o complemento é anexado e o registro volta à fila |
| RF-A13 | O sistema deverá sinalizar ao validador possíveis registros duplicados, com grupo de fauna igual, mesma data e local dentro de uma distância configurável | NEC-A04, HIP07 | Dados dois registros nessas condições, então ambos exibem o alerta; o validador decide unir ou manter. A distância é parâmetro configurável, com valor inicial a definir (DUV07) |
| RF-A14 | O sistema deverá permitir a qualquer usuário consultar registros por espécie, local, período e status de validação, com filtros combináveis | NEC-A10, NEC-A04 | Dados filtros combinados, então só retornam registros que atendem a todos e cada resultado exibe seu status |
| RF-A15 | O sistema deverá permitir exportar registros validados em formato tabular com local, data, espécie, quantidade e condição | NEC-A06 | Dado um conjunto filtrado, então o arquivo gerado contém apenas registros validados e as colunas listadas |
| RF-A16 | O sistema deverá permitir ao administrador cadastrar instituições parceiras e aprovar ou revogar validadores | NEC-A09, DEC-A03 | Dado um validador revogado, então ele perde o acesso à fila imediatamente |
| RF-A17 | O sistema deverá permitir ao administrador ocultar ou remover registros inadequados, informando o motivo | NEC-A09 | Dado um registro ocultado, então ele deixa de aparecer na consulta e o motivo fica registrado |
| RF-A18 | O sistema deverá permitir ao administrador consultar a quantidade de observadores por tipo e de registros por período | NEC-A11 | Dado um período, então são exibidos os totais por tipo de observador |
| RF-A19 | O sistema deverá permitir ao validador ou administrador marcar um registro como sensível e reduzir a precisão da localização exibida a usuários sem perfil autorizado | NEC-A08, RN-A10 | Dado um registro sensível, quando consultado por usuário sem perfil autorizado, então exibe apenas município |


## 3. Requisitos não funcionais (RNF)

Categorias do Módulo A: usabilidade, desempenho e disponibilidade (segurança e privacidade ficam com o Módulo B).
Valores numéricos são **propostas da equipe**, sem validação com usuários.

| ID | Categoria | Descrição | Origem | Critério de verificação | Justificativa do valor |
|---|---|---|---|---|---|
| RNF-A01 | Usabilidade | Um usuário sem treinamento deve concluir um registro apenas com os campos obrigatórios em até 2 minutos | NEC-A02, HIP06 | Teste de uso com 5 pessoas: pelo menos 4 concluem em até 2 minutos | Valor proposto: a necessidade é registrar rápido para não desistir; sem dado de campo |
| RNF-A02 | Usabilidade | O registro deve ser utilizável em tela de smartphone de 360 px de largura, sem rolagem horizontal | NEC-A02, HIP05 | Inspeção nas larguras 360 px e 1280 px, nas telas de registro e consulta | Registro tende a ocorrer em campo (HIP05) |
| RNF-A03 | Usabilidade | Todos os textos devem estar em português do Brasil e o campo de espécie deve aceitar nome popular e científico | NEC-A01, NEC-A03 | Revisão de todos os rótulos; cadastro de uma espécie pelos dois tipos de nome | Público inclui leigos (ENV01) |
| RNF-A04 | Usabilidade | O contraste entre texto e fundo deve ser de pelo menos 4,5:1 | NEC-A01 | Medição com ferramenta de contraste nas telas principais | Parâmetro usual de acessibilidade (nível AA do WCAG 2.1); público amplo |
| RNF-A05 | Desempenho | A consulta com filtros deve responder em até 3 segundos em 95% das requisições, com base de até 50.000 registros | NEC-A10 | Teste de carga com 50.000 registros fictícios e 100 consultas | Valor proposto: ordem de grandeza maior que as 2.022 avistagens de um período em uma única APA [RA1] |
| RNF-A06 | Desempenho | O envio de um registro sem mídia deve confirmar o recebimento em até 10 segundos, e o envio de até 3 fotos de até 2 MB cada, em até 60 segundos, em conexão de 1 Mbps | NEC-A02, HIP05 | Teste com limitação de banda a 1 Mbps: registro sem mídia e registro com 3 fotos de 2 MB, medindo o tempo até a confirmação | Valor proposto: 3 fotos de 2 MB somam 48 Mbit, ou 48 s a 1 Mbps, com folga para a sobrecarga de transmissão; o texto sem mídia é pequeno e cabe nos 10 s |
| RNF-A07 | Disponibilidade | O sistema deve estar disponível em pelo menos 99% do tempo em cada mês | NEC-A02 | Monitoramento mensal de disponibilidade | Valor proposto: não é serviço de emergência, então 99% (cerca de 7 horas de indisponibilidade por mês) é considerado suficiente |
| RNF-A08 | Disponibilidade | Dados já preenchidos em um registro não podem ser perdidos por queda de conexão | NEC-A02, HIP05 | Simular queda de conexão antes do envio; ao reconectar, os dados continuam preenchidos | Conexão instável em campo (HIP05) |
| RNF-A09 | Disponibilidade | Os registros devem ter cópia de segurança diária, com restauração testada em até 4 horas | NEC-A09 | Restaurar uma cópia em ambiente de teste e medir o tempo | Valor proposto: base de dados científicos |


## 4. Regras de negócio (RN)

| ID | Regra | Origem | Requisitos relacionados |
|---|---|---|---|
| RN-A01 | Todo registro nasce com status "pendente de validação" e só passa a "validado" por decisão de um validador | NEC-A04 | RF-A01, RF-A11 |
| RN-A02 | Somente validadores aprovados por um administrador podem validar registros | NEC-A09, DEC-A03 | RF-A11, RF-A16 |
| RN-A03 | Um validador não pode validar um registro de sua própria autoria | NEC-A04 | RF-A11 |
| RN-A04 | Os campos obrigatórios do registro são local, data e hora e grupo de fauna | NEC-A02, NEC-A03 | RF-A01 |
| RN-A05 | Apenas cetáceos e tartarugas marinhas são aceitos neste módulo | DEC-A01 | RF-A01 |
| RN-A06 | A data e hora do avistamento não pode ser posterior ao momento do registro | NEC-A03 | RF-A01 |
| RN-A07 | Animal em terra não é contado como avistamento e segue para o fluxo de encalhes | INT-01 | RF-A06 |
| RN-A08 | Registros rejeitados continuam armazenados com o motivo, visíveis ao autor e ao administrador, e não aparecem na consulta pública | NEC-A04 | RF-A11, RF-A14 |
| RN-A09 | Nome e e-mail do observador não aparecem na consulta pública | NEC-A08, RES-A03 | RF-A14, RF-A07 |
| RN-A10 | Em registros sensíveis, a localização exibida a usuários sem perfil autorizado tem precisão reduzida ao município | NEC-A08, CON-A02 | RF-A19 |
| RN-A11 | Registros com mídia têm prioridade de validação sobre os sem mídia | DEC-A06 | RF-A10 |


## 5. Cobertura das necessidades

| Necessidade | Requisitos que a atendem |
|---|---|
| NEC-A01 | RF-A01, RNF-A03, RNF-A04 |
| NEC-A02 | RF-A01, RF-A04, RN-A04, RNF-A01, RNF-A02, RNF-A06, RNF-A07, RNF-A08 |
| NEC-A03 | RF-A01, RF-A02, RF-A03, RF-A10, RF-A11, RF-A12, RN-A04, RN-A06, RN-A11 |
| NEC-A04 | RF-A10, RF-A11, RF-A13, RF-A14, RN-A01, RN-A03, RN-A08 |
| NEC-A05 | RF-A08, RF-A09 |
| NEC-A06 | RF-A04, RF-A15 |
| NEC-A07 | RF-A05 |
| NEC-A08 | RF-A19, RN-A09, RN-A10 (detalhamento de segurança e privacidade fica com o Módulo B) |
| NEC-A09 | RF-A16, RF-A17, RN-A02, RNF-A09 |
| NEC-A10 | RF-A14, RNF-A05 |
| NEC-A11 | RF-A07, RF-A18 |

## 6. Pendências e dependências

- RF-A06 depende de o Módulo B definir como recebe um registro de encalhe (INT-01); alinhar com o parceiro.
- RF-A13: valor inicial da distância e do intervalo de duplicidade ainda não definido (DUV07).
- DUV04 (dados pessoais e localização sensível): requisitos de segurança e privacidade serão detalhados no Módulo B.
- RNF-A01, RNF-A05, RNF-A06, RNF-A07 e RNF-A09 usam valores propostos, não confirmados com envolvidos reais.