# Etapa 5 · Consolidação MoSCoW

> Autor: José Luiz · Revisor: parceiro · Status: proposta para revisão conjunta (item 8 do plano)

## 1. Técnica e critérios

Os [documentos de Avistamentos](modulo-a.md) e [Encalhes](modulo-b.md) mantêm suas classificações. A leitura conjunta segue fluxo central, dependências, risco e evidência, nessa ordem. Os níveis de evidência permanecem os das necessidades originais (DA01 e D02).

## 2. Prioridades dos módulos

| Módulo | Tipo | Must | Should | Could | Won't have this time | Total |
|---|---|---:|---:|---:|---:|---:|
| Avistamentos | RF | 9 | 6 | 3 | 1 | 19 |
| Avistamentos | RNF | 2 | 7 | 0 | 0 | 9 |
| Avistamentos | RN | 11 | 0 | 0 | 0 | 11 |
| **Avistamentos** | **Subtotal** | **22** | **13** | **3** | **1** | **39** |
| Encalhes | RF | 9 | 2 | 1 | 0 | 12 |
| Encalhes | RNF | 6 | 0 | 0 | 0 | 6 |
| Encalhes | RN | 8 | 1 | 0 | 0 | 9 |
| **Encalhes** | **Subtotal** | **23** | **3** | **1** | **0** | **27** |
| **Sistema** | **Total** | **45** | **16** | **4** | **1** | **66** |

A contagem usa cada identificador uma vez. Em Avistamentos, RF-A13 passou a Won't have this time após a auditoria (DEF-A05) e RN-A11 passou a Must, por fazer parte do critério de RF-A10. Em Encalhes, RF-B07 é Could, RF-B08, RF-B12 e RN-B05 são Should e os demais são Must. RN-B05 é obrigatória sempre que RF-B08 estiver disponível.

## 3. Fluxo central e dependências

O núcleo de Avistamentos cobre cadastro, registro, validação e consulta. O de Encalhes cobre reporte, coordenação, triagem, acompanhamento, encerramento e retorno protegido ao notificante.

- **Repasse.** RF-A06, RN-A07 e RF-B05 são Must. DEC-A08 e DEC-B07 são complementares. O aviso recebido conserva a origem, entra como suspeita e segue para avaliação em RF-B06. RF-B07 é Could e o encerramento regular de RF-B10 segue RN-B08 independentemente do retorno.
- **Operação de Encalhes.** RF-B03 e RF-B09 permitem consulta básica sem os filtros e resumos de RF-B12. RF-B11 e RNF-B02 verificam o isolamento com avisos separados. Os critérios de RNF-B05 e RNF-B06 cobrem as ações da versão e repetem as verificações específicas quando houver vínculo em RF-B08.
- **Proteção compartilhada.** RNF-B01 a RNF-B04 são Must e complementam RN-A09, RN-A10 e RF-A19. A proteção antes da avaliação de sensibilidade está prevista em Encalhes. A criptografia das cópias existentes (RNF-B04) é independente da frequência e da meta de restauração de RNF-A09 (Should). RNF-B05 e RNF-B06 protegem o histórico de Encalhes. Consulta pública de avistamentos, resumo operacional e retorno privado têm finalidades e permissões distintas.
- **Complementos.** Os dois módulos tratam duplicatas de formas distintas. RF-A13 foi retirado desta versão após a auditoria (DEF-A05), e a duplicidade em Avistamentos segue como DUV07. RF-B08 é Should e prevê vínculo avaliado pela equipe, preservando os relatos. Cadastro de Avistamentos, reporte direto de Encalhes e os retornos de cada módulo conservam regras próprias.

Em Avistamentos, NEC-A01 depende de verificação com o público e NEC-A08 de controles compartilhados. Adiar os complementos pode reduzir a cobertura de NEC-A05 (retorno), NEC-A06 (exportação), NEC-A07 (registros da mesma saída) e NEC-A11 (indicadores). Em Encalhes, NEC-B04 e NEC-B06 ficam parciais sem equipe que assuma, NEC-B05 e NEC-B07 dependem do alinhamento de INT-01, e NEC-B09 depende de permissões e retenção. Adiar RF-B08 e RF-B12 afeta NEC-B08 e NEC-B10. [Cobertura de Avistamentos](../04-requisitos/modulo-a.md) · [Cobertura de Encalhes](../04-requisitos/modulo-b.md)

## 4. Conflitos e pontos a revisar

| Identificadores | Evidência e impacto | Alteração recomendada para revisão | Situação após a auditoria |
|---|---|---|---|
| INT-01, RF-A06, RF-B05, RN-A07 | O critério de A prevê entregar os dados informados e retirar o aviso da fila. B recebe os dados autorizados. Falta definir os campos permitidos e o tratamento de falha, com risco de aviso sem destino | Acordar campos, confirmação de entrega e recuperação. Preservar o ID de origem no reenvio. Se RF-B07 entrar na versão, alinhar RN-A04 e o destino quando o retorno for recusado ou ficar sem resposta (aprovação conjunta) | Pendente: depende de alinhamento conjunto (DEF-A07) |
| RF-A10, RN-A11 | A ordenação por mídia consta no critério Must de RF-A10 e na regra Should RN-A11. Adiar a regra deixa o critério da fila em aberto | Rever a fila básica e a condição de aplicação da ordenação. Qualquer mudança de prioridade passa pela revisão em dupla | Resolvido: RN-A11 passou a Must |
| UC-A01, UC-A07, RF-A08, RF-A09, RF-A13 | Os fluxos principais incluem confirmação, notificação ou alertas de duplicidade. Esses RF são Should ou Could. Adiá-los deixa etapas dos fluxos sem cobertura no recorte Must | Condicionar os passos aos RF disponíveis e verificar separadamente o registro e a decisão de validação (revisão de Avistamentos) | Resolvido: RF-A13 retirado (DEF-A05); passos condicionados a RF-A05, RF-A08 e RF-A09 em `06-casos-de-uso/modulo-a.md` |
| RF-A15, RN-A10, RF-A19, RNF-B03 | A exportação inclui local. O critério de RF-A15 não explicita a proteção de localização sensível na saída tabular | Conferir autorização e redução da precisão também na exportação e nos anexos (aprovação conjunta em DUV04) | Resolvido em parte: RF-A15 passou a respeitar RN-A10; perfis pendentes de alinhamento com RNF-B03 (DEF-A02) |
| RNF-A06 | O critério propõe 10 s para até três fotos de 5 MB a 1 Mbps. Se a confirmação depender da transferência completa, o limite teórico é de cerca de 120 s, desconsiderando sobrecarga | Distinguir confirmação do aviso de conclusão do envio das fotos ou rever a meta (auditoria de Avistamentos) | Resolvido: meta revista para 3 fotos de 2 MB em até 60 s (DEF-A08) |

As evidências estão nas tabelas e nos critérios das especificações e nos [fluxos de Avistamentos](../06-casos-de-uso/modulo-a.md). Os ajustes ficam para revisão das entregas correspondentes.

## 5. Decisões compartilhadas

| Ponto | Documentado nos módulos | Proposta para alinhamento |
|---|---|---|
| D01, D02, D03 | DEC-A04 e DEC-B04 convergem no papel complementar ao SIMBA/PMP. D02 documenta elicitação documental com cenário declarado. DEC-A07 e os artefatos B seguem o prefixo por módulo | Confirmar D01 e D03 em dupla. Manter D02 e o nível de evidência das hipóteses |
| DUV01 e DUV02 | DEC-A01 e DEC-B01 convergem em cetáceos e tartarugas. DEC-A02 e DEC-B02 adotam o litoral brasileiro para registro | Confirmar o recorte e admitir grupo incerto no aviso direto de Encalhes. Distinguir área de registro da disponibilidade de atendimento |
| DUV03 e DUV09 | DEC-A03 trata da validação. DEC-B03 e DEC-B08 tratam de coordenação, aceite e responsabilidade | Definir instituições, cobertura e quem decide o destino ou o eventual encerramento sem aceite |
| DUV04 | RN-A09, RN-A10, RF-A19 e DEC-B10 restringem exposição. RNF-B03 protege o local antes da avaliação em Encalhes | Definir perfis, precisão, acesso ao histórico e retenção. Avaliar a extensão da proteção preventiva a Avistamentos |
| DUV05, DUV06 e DUV10 | DEC-A05 exige cadastro em A e DEC-B05 admite aviso direto sem cadastro em B. DEC-A06 e DEC-B06 admitem mídia opcional, com fila por mídia prevista em A | Confirmar os mínimos por fluxo e o tratamento do aviso incompleto, sem estender o cadastro ao reporte direto de Encalhes |
| DUV07 e DUV08 | DEC-B09 prevê vínculo avaliado. Em Avistamentos, o alerta de RF-A13 foi retirado desta versão (DEF-A05). Encalhes usa comprovante individual, e Avistamentos propõe retorno em RF-A09 | Definir critérios de duplicidade, conteúdo e prazo de retorno e limite de tentativas inválidas |
| INT-01 | DEC-A08 e DEC-B07 descrevem envio e recebimento. RF-B07 deixa o retorno como complemento | Rever os critérios de entrega, classificação técnica e retorno registrados na seção 4 antes da aprovação conjunta |
