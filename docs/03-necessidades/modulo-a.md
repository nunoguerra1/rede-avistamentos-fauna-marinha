# Etapa 3 · Módulo A — Avistamentos

> Autor: Nuno Guerra · Auditoria: José Luiz (etapa 8) · Status: revisado após a auditoria (DEF-A01 a DEF-A15)
> Base: análise documental da etapa 2 (nenhuma necessidade confirmada por envolvido real até agora).

## 1. Necessidades

| ID | Necessidade (o que e por quê) | Envolvido | Origem | Evidência |
|---|---|---|---|---|
| NEC-A01 | Poder comunicar um avistamento sem precisar saber a qual instituição ou região ele pertence, para que a informação não se perca | ENV01 | HIP01; [R4] | HIP |
| NEC-A02 | Registrar um avistamento rapidamente, mesmo com informação incompleta, para não desistir de registrar no momento | ENV01, ENV03 | HIP | HIP |
| NEC-A03 | Que o registro traga as informações mínimas para identificar e validar o animal (onde, quando, o que foi visto, evidência visual), para o validador não precisar recontatar quem registrou | ENV04 | ACH04; [R6] | INF |
| NEC-A04 | Distinguir registros já validados dos ainda não validados, para usar os dados com a confiança adequada | ENV04, ENV05 | [R7]; HIP04 | INF |
| NEC-A05 | Saber que o registro foi recebido e, quando aplicável, receber a confirmação da espécie, para se sentir ouvido e aprender | ENV01, ENV03 | HIP | HIP |
| NEC-A06 | Receber os registros em campos padronizados e compatíveis com os usados pelos sistemas existentes, para não refazer a organização dos dados | ENV05, ENV07 | [R1]; [R6] | INF |
| NEC-A07 | Registrar vários avistamentos de uma mesma saída sem repetir os dados comuns, para não atrapalhar a operação | ENV02 | ACH02 | INF |
| NEC-A08 | Ter proteção dos dados pessoais de quem registra e da localização de animais ou áreas sensíveis, para evitar riscos às pessoas e aos animais | ENV01 a ENV05 | DUV04; [R10] | INF |
| NEC-A09 | Moderar registros inadequados e gerenciar quem pode validar, para manter a qualidade e a segurança da base | ENV06 | HIP | HIP |
| NEC-A10 | Consultar os registros por espécie, local e período, para estudar a ocorrência dos animais | ENV04, ENV05 | [R6]; ACH02 | INF |
| NEC-A11 | Conhecer o perfil de quem contribui, para avaliar engajamento e a base de voluntários | ENV05 | ACH03 | INF |

## 2. Restrições

| ID | Restrição | Origem | Evidência |
|---|---|---|---|
| RES-A01 | O sistema é complementar ao SIMBA/PMP, não substituto | Decisão D01 | Decisão da equipe |
| RES-A02 | Sem integração técnica com o SIMBA nesta versão | Escopo da etapa 1 | Decisão da equipe |
| RES-A03 | Tratamento de dados pessoais deve seguir a legislação aplicável (Lei Geral de Proteção de Dados, Lei 13.709/2018) | Lei | [R10] em `docs/referencias.md` |

## 3. Hipóteses novas

| ID | Hipótese | Como confirmar |
|---|---|---|
| HIP05 | O registro costuma ser feito em campo, com sinal de internet instável | T2 (pergunta 6) e T3 |
| HIP06 | Observadores desistem de registrar quando o processo exige muitos dados | T2 (pergunta 6) |
| HIP07 | O mesmo animal ou grupo pode ser registrado por várias pessoas, gerando duplicidade | T3 (perguntas 3 e 7) |


## 4. Dúvidas pendentes

As dúvidas DUV01 a DUV04 (etapa 1) continuam abertas. Novas:

| ID | Dúvida | Impacto | Como resolver |
|---|---|---|---|
| DUV05 | O observador precisa se identificar ou pode registrar de forma anônima? | Afeta NEC-A01, NEC-A05, NEC-A08, NEC-A11 e a credibilidade dos dados | T2 (pergunta 8) e T3 |
| DUV06 | A foto ou vídeo é obrigatória para validar? | Afeta NEC-A02 e NEC-A03 | T3 (pergunta 2) |
| DUV07 | Como tratar registros duplicados do mesmo animal ou grupo? | Afeta NEC-A04 e NEC-A10 (HIP07) | T3 (pergunta 3) |
| DUV08 | Qual o prazo aceitável para o retorno ao observador? | Afeta NEC-A05 | T2 (pergunta 7) e T3 (pergunta 7) |

Situação após a etapa 4: DUV05 e DUV06 foram resolvidas provisoriamente por decisão da equipe (DEC-A05 e DEC-A06), sem
confirmação de envolvidos reais. DUV07 segue aberta (RF-A13 retirado desta versão). DUV08 segue aberta: RF-A09 exibe o
resultado assim que a decisão é salva, sem prazo de validação definido.


## 5. Conflitos e tensões entre necessidades

| ID | Necessidades em tensão | Descrição | Decisão de análise |
|---|---|---|---|
| CON-A01 | NEC-A02 x NEC-A03 | Quem registra quer rapidez e pouca informação; o validador precisa de dados mínimos | Em aberto. Hipótese de trabalho: diferenciar o mínimo indispensável do complementar. O mínimo depende de T3 (DUV06) |
| CON-A02 | NEC-A10 x NEC-A08 | Consultar registros por local x proteger localização sensível | Em aberto. Hipótese de trabalho: precisão da localização depender de quem consulta. Depende de T3 (pergunta 5) |
| CON-A03 | NEC-A01 x NEC-A11 | Registrar com o mínimo de atrito (inclusive anônimo) x conhecer o perfil de quem contribui | Em aberto. Depende de DUV05 |

Os três conflitos receberam decisão na etapa 5 ([priorização do Módulo A](../05-priorizacao-e-conflitos/modulo-a.md), seção 4).

## 6. Interface com o Módulo B

| ID | Ponto de contato | Descrição | Ação |
|---|---|---|---|
| INT-01 | Avistamento x encalhe | Um animal na areia pode ser confundido com um avistamento comum [R8]. É preciso definir quando um registro deixa de ser avistamento e vira ocorrência de encalhe, e quem faz essa passagem | Alinhar com o parceiro e refletir na definição de "avistamento" do glossário |

## 7. Decisões de análise

- **DA01:** necessidades de nível HIP e INF permanecem registradas, mas não serão tratadas como confirmadas na priorização.
- **DA02:** as necessidades NEC-A01 a NEC-A11 descrevem o que o envolvido precisa, sem fixar solução. As soluções entram apenas como requisitos na etapa 4.
- **DA03:** como T2 e T3 não serão aplicadas (D02), nenhuma necessidade chegará ao nível CONF nesta versão. Isso é
  registrado como limitação e deve ser confirmado em situação real.