# Etapa 6 · Módulo A — Casos de uso

> Autor: Nuno Guerra · Auditoria: José Luiz (etapa 8) · Status: revisado após a auditoria (DEF-A01 a DEF-A15)

## 1. Diagrama

![Diagrama de casos de uso do Módulo A](../../diagramas/export/casos-de-uso-modulo-a.png)

Fonte editável: diagramas/src/casos-de-uso-modulo-a.puml. O diagrama é apresentado em duas partes, uma por módulo, para manter a legibilidade; o ponto de contato é UC-A04 incluindo UC-B04, presente nas duas.

Decisões de modelagem:

- Os casos de uso e atores do Módulo B (UC-B01 a UC-B10) foram definidos pelo parceiro e aparecem no diagrama do Módulo B (diagramas/export/casos-de-uso-modulo-b.png); aqui só o UC-B04 é mostrado como referência.
- Operador de turismo e voluntário são **tipos** de observador (RF-A07), não atores separados.
- O SIMBA não aparece como ator porque não há integração técnica nesta versão (RES-A02).
- `UC-A04` inclui `UC-B04` (INT-01): encaminhar um animal em terra executa o recebimento do encaminhamento no Módulo B.
- `UC-A08` estende `UC-A07`: pedir informação adicional só acontece quando o validador considera o registro insuficiente.

## 2. Catálogo de casos de uso

| UC | Nome | Atores | Requisitos | Regras |
|---|---|---|---|---|
| UC-A01 | Registrar avistamento | Observador | RF-A01, A02, A04, A05, A08 | RN-A01, A04, A05, A06, A07 |
| UC-A02 | Cadastrar observador | Observador | RF-A07 | RN-A09 |
| UC-A03 | Anexar foto ou vídeo | Observador | RF-A03 | RN-A11 |
| UC-A04 | Encaminhar animal em terra ao fluxo de encalhes | Observador | RF-A06 | RN-A07 |
| UC-A05 | Consultar registros | Observador, Validador, Administrador, Instituição de monitoramento | RF-A14 | RN-A08, A09, A10 |
| UC-A06 | Exportar registros validados | Instituição de monitoramento | RF-A15 | — |
| UC-A07 | Validar registro | Validador | RF-A10, A11 | RN-A01, A02, A03, A08, A11 |
| UC-A08 | Solicitar e fornecer informação adicional | Validador, Observador | RF-A12 | — |
| UC-A09 | Acompanhar resultado da validação | Observador | RF-A09 | — |
| UC-A10 | Gerenciar validadores e instituições | Administrador | RF-A16 | RN-A02 |
| UC-A11 | Moderar registros | Administrador | RF-A17 | — |
| UC-A12 | Consultar indicadores de observadores | Administrador | RF-A18 | — |
| UC-A13 | Marcar registro como sensível | Validador, Administrador | RF-A19 | RN-A10 |

Os requisitos não funcionais (RNF-A01 a A09) são transversais e não pertencem a um caso de uso específico.

Passos que dependem de requisitos Should ou Could só ocorrem quando o requisito estiver na versão: em UC-A01, o passo 9
(confirmação, RF-A08, Should) e o fluxo 9a (RF-A05, Could); em UC-A07, o aviso ao observador no passo 7 (RF-A09, Should).
A criação do registro e a decisão de validação, que são Must, são verificadas sem depender desses passos.


## 3. Descrição textual: UC-A01 Registrar avistamento

| Campo | Conteúdo |
|---|---|
| Objetivo | Registrar um avistamento de cetáceo ou tartaruga marinha para que seja validado e possa ser consultado |
| Ator principal | Observador |
| Pré-condições | Observador cadastrado (UC-A02) e autenticado |
| Pós-condições (sucesso) | Registro criado com status "pendente de validação" e identificador único; observador recebe a confirmação |
| Requisitos relacionados | RF-A01, RF-A02, RF-A04, RF-A05, RF-A08; RN-A01, RN-A04, RN-A05, RN-A06, RN-A07; RNF-A01, RNF-A02, RNF-A08 |

### Fluxo principal
1. O observador solicita registrar um avistamento.
2. O sistema apresenta os campos obrigatórios (local, data e hora, grupo de fauna) e os opcionais (espécie, quantidade, comportamento, descrição).
3. O observador informa o local por ponto no mapa, coordenadas ou município e praia (RF-A04).
4. O observador informa data e hora e o grupo de fauna (cetáceo ou tartaruga marinha).
5. O observador preenche, se quiser, os campos opcionais (RF-A02).
6. O observador confirma o envio.
7. O sistema verifica os campos obrigatórios e as regras RN-A04, RN-A05 e RN-A06.
8. O sistema cria o registro com status "pendente de validação" e identificador único (RN-A01).
9. O sistema confirma o recebimento e exibe o identificador (RF-A08).

### Fluxos alternativos
- **4a.** O observador anexa foto ou vídeo: executa UC-A03 (extensão).
- **4b.** O observador marca "animal na areia": executa UC-A04; o registro não segue para a validação de avistamento (RN-A07).
- **9a.** O observador quer registrar outro avistamento da mesma saída: o sistema oferece um novo registro com data, local e observador do registro anterior já preenchidos (RF-A05).

### Fluxos de exceção
- **1e.** Observador não cadastrado: o sistema informa que o cadastro é necessário, e o registro só prossegue depois do UC-A02, executado como caso de uso separado.
- **7e.** Campo obrigatório em branco: o sistema indica o campo e não cria o registro.
- **7f.** Data e hora posterior ao momento do registro: o sistema recusa e informa o motivo (RN-A06).
- **7g.** Grupo de fauna não aceito: o sistema informa que apenas cetáceos e tartarugas marinhas são aceitos (RN-A05).
- **6e.** Falha de conexão no envio: os dados preenchidos são mantidos e o envio pode ser repetido (RNF-A08).

### Resultado esperado
Avistamento armazenado, identificável e disponível na fila do validador.


## 4. Descrição textual: UC-A07 Validar registro

| Campo | Conteúdo |
|---|---|
| Objetivo | Confirmar ou rejeitar um registro de avistamento, garantindo a qualidade dos dados |
| Ator principal | Validador |
| Pré-condições | Validador aprovado por um administrador (RN-A02) e ao menos um registro pendente |
| Pós-condições (sucesso) | Registro com status atualizado; validador, data e hora registrados; observador informado do resultado |
| Requisitos relacionados | RF-A10, RF-A11, RF-A09; RN-A01, RN-A02, RN-A03, RN-A08, RN-A11 |

### Fluxo principal
1. O validador solicita a fila de registros pendentes.
2. O sistema lista os registros, com os que têm mídia antes dos demais (RF-A10, RN-A11).
3. O validador seleciona um registro.
4. O sistema exibe os dados e a mídia do registro.
5. O validador confere a espécie e as demais informações.
6. O validador marca o registro como "validado", informando a espécie confirmada.
7. O sistema atualiza o status, registra validador, data e hora (RF-A11) e informa o observador (RF-A09).

### Fluxos alternativos
- **6a.** O validador rejeita o registro, informando o motivo (RN-A08).
- **6b.** O validador considera o registro insuficiente: executa UC-A08 (extensão) e o registro fica "necessita mais informação".
- **6c.** O registro é sensível: executa UC-A13 (extensão).

### Fluxos de exceção
- **3e.** O registro é de autoria do próprio validador: o sistema impede a validação (RN-A03).
- **1e.** Não há registros pendentes: o sistema informa que a fila está vazia.
- **7e.** Falha ao salvar a decisão: o sistema não altera o status e informa o erro.

### Resultado esperado
Registro validado ou rejeitado, com histórico da decisão.