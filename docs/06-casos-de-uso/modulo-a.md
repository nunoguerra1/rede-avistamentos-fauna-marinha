# Etapa 6 · Módulo A — Casos de uso

> Autor: Nuno Guera · Revisor: parceiro (Módulo B) · Status: rascunho em revisão

## 1. Diagrama

![Diagrama de casos de uso](../../diagramas/export/casos-de-uso.png)

Fonte editável: `diagramas/src/casos-de-uso.puml`.

Decisões de modelagem:

- Os casos de uso do Módulo B (UC-B01 e UC-B02) e seus atores são **provisórios**: o parceiro define e ajusta no PR dele.
- Operador de turismo e voluntário são **tipos** de observador (RF-A07), não atores separados.
- O SIMBA não aparece como ator porque não há integração técnica nesta versão (RES-A02).
- `UC-A04` inclui `UC-B01` (INT-01): encaminhar um animal em terra ao fluxo de encalhes executa o reporte de encalhe. A confirmar com o parceiro.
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
| UC-A07 | Validar registro | Validador | RF-A10, A11, A13 | RN-A01, A02, A03, A08, A11 |
| UC-A08 | Solicitar e fornecer informação adicional | Validador, Observador | RF-A12 | — |
| UC-A09 | Acompanhar resultado da validação | Observador | RF-A09 | — |
| UC-A10 | Gerenciar validadores e instituições | Administrador | RF-A16 | RN-A02 |
| UC-A11 | Moderar registros | Administrador | RF-A17 | — |
| UC-A12 | Consultar indicadores de observadores | Administrador | RF-A18 | — |
| UC-A13 | Marcar registro como sensível | Validador, Administrador | RF-A19 | RN-A10 |

Os requisitos não funcionais (RNF-A01 a A09) são transversais e não pertencem a um caso de uso específico.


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
- **9a.** O observador quer registrar outro avistamento da mesma saída: o sistema oferece um novo registro com data, local de partida e observador já preenchidos (RF-A05).

### Fluxos de exceção
- **1e.** Observador não cadastrado: o sistema o leva ao UC-A02.
- **7e.** Campo obrigatório em branco: o sistema indica o campo e não cria o registro.
- **7f.** Data e hora posterior ao momento do registro: o sistema recusa e informa o motivo (RN-A06).
- **7g.** Grupo de fauna não aceito: o sistema informa que apenas cetáceos e tartarugas marinhas são aceitos (RN-A05).
- **6e.** Falha de conexão no envio: os dados preenchidos são mantidos e o envio pode ser repetido (RNF-A08).

### Resultado esperado
Avistamento armazenado, identificável e disponível na fila do validador.