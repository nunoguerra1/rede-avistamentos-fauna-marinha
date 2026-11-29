# Etapa 5 · Módulo B — Priorização e conflitos

> Autor: José Luiz · Revisor: parceiro · A priorização conjunta dos dois módulos será consolidada depois.

## 1. Técnica e critérios

Técnica **MoSCoW** (Must = essencial, Should = importante, Could = desejável, Won't have this time = fora desta versão). Critérios, nesta ordem:

1. **Fluxo central** — o item é indispensável para reportar, encaminhar, avaliar ou acompanhar um encalhe?
2. **Dependência** — quais requisitos precisam dele para funcionar?
3. **Risco** — a ausência pode deixar um aviso sem destino, expor dados ou comprometer o histórico?
4. **Evidência** — a necessidade tem nível DOC ou INF, ou decorre de uma hipótese (HIP)?

Proposta de versão inicial baseada nos [requisitos](../04-requisitos/modulo-b.md) e na [análise das necessidades](../03-necessidades/modulo-b.md). Os níveis de evidência seguem DA01.

## 2. Priorização dos RF

| Requisito | Prioridade | Justificativa |
|---|---|---|
| RF-B01 | Must | Entrada do módulo e emissão do comprovante de RF-B11 (NEC-B01, DEC-B05, HIP01) |
| RF-B02 | Must | Dados iniciais para localizar e avaliar um aviso, mesmo incompleto (NEC-B02, NEC-B03, RN-B01, HIP03) |
| RF-B03 | Must | Registra o destino e o aceite necessário para iniciar a triagem (NEC-B04, RN-B03, RN-B04) |
| RF-B04 | Must | Mantém avisos sem equipe com a coordenação e registra tentativas de repasse (NEC-B04, HIP08, DUV09) |
| RF-B05 | Must | Recebe a suspeita de RF-A06 e preserva sua origem (NEC-B05, DEC-B07, INT-01) |
| RF-B06 | Must | A equipe responsável avalia a suspeita e justifica a classificação, preservando o relato (NEC-B03, NEC-B05, RN-B02, HIP04) |
| RF-B07 | Could | Aproveita casos reclassificados. Requer aceite do Módulo A e acordo sobre INT-01, sem bloquear RF-B05 (NEC-B05, RN-B06) |
| RF-B08 | Should | Reduz retrabalho. Se adiado, os avisos podem seguir separados (NEC-B08, HIP07, RN-B05) |
| RF-B09 | Must | Dá continuidade ao caso com situação, providência e responsável (NEC-B06, RN-B04) |
| RF-B10 | Must | Permite encerrar na triagem ou no acompanhamento com desfecho documentado ou motivo de sua ausência (NEC-B06, RN-B08) |
| RF-B11 | Must | Cumpre o acompanhamento de RF-B01 com acesso protegido por aviso (NEC-B07, RN-B07, RNF-B01, RNF-B02) |
| RF-B12 | Should | Apoia consulta e resumo por trecho, condição e situação. RF-B09 já cobre o caso individual (NEC-B10, DEC-B10) |

Na [priorização de Avistamentos](modulo-a.md), RF-A06 e RN-A07 são Must. Para o repasse previsto em DEC-A08, RF-B05 é indispensável: recebe como suspeita o aviso retirado da fila de Avistamentos. A entrega depende de INT-01. O caminho de volta (RF-B07) exige aceite e compatibilidade com RN-A04.

## 3. Priorização dos RNF e das RN

| Requisito | Prioridade | Justificativa |
|---|---|---|
| RNF-B01 | Must | Identifica quem atua no caso e protege o comprovante (RF-B01, RF-B11) |
| RNF-B02 | Must | Protege contatos e detalhes internos, inclusive no repasse (NEC-B09, RN-B07) |
| RNF-B03 | Must | Restringe a posição precisa, inclusive antes da avaliação de sensibilidade em Encalhes (NEC-B09, RN-B07) |
| RNF-B04 | Must | Protege dados pessoais e posições precisas no envio, armazenamento e cópias (NEC-B09, RES-B04) |
| RNF-B05 | Must | Permite reconstruir classificação, encaminhamento, aceite, mudanças de situação e desfecho (NEC-B05, NEC-B06) |
| RNF-B06 | Must | Preserva o relato original e restringe o acesso à trilha de auditoria (NEC-B05, NEC-B09) |
| RN-B01 a RN-B04 | Must | Definem dados mínimos, responsabilidade, triagem e situação |
| RN-B05 | Should | Acompanha RF-B08. Se houver vínculo, preservar dados, origem e permissões é obrigatório |
| RN-B06 a RN-B08 | Must | Separam relato e avaliação, protegem o retorno e regem o encerramento. As condições de retorno ao Módulo A valem se RF-B07 estiver disponível |
| RN-B09 | Must | Mantém o atendimento no escopo e limita a consulta à finalidade operacional (RES-B01 a RES-B03) |

RF-B01 e RF-B11 dependem dos controles do comprovante e das permissões. RF-B03 registra o aceite que habilita a triagem (RF-B06). RF-B04 cobre os avisos ainda sem destino, inclusive os recebidos por RF-B05. RF-B09 e RF-B10 exigem equipe responsável. A trilha cobre as ações do fluxo central. Verificar RF-B11 com avisos separados. Repetir após vínculo se RF-B08 estiver disponível. Verificar o retorno a Avistamentos se RF-B07 for incluído.

RNF-B01 a RNF-B04 são compartilhados. A proteção de contato e localização complementa RN-A09, RN-A10 e RF-A19, todos Must. A proteção antes da avaliação de sensibilidade é proposta para Encalhes (DUV04). RNF-B05 e RNF-B06 cobrem seu histórico.
