# Validação dos requisitos

A auditoria cruzada respondeu à pergunta da verificação: os artefatos estão escritos de forma clara, consistente e
verificável? Esta seção trata da outra pergunta: os requisitos representam as necessidades levantadas e respondem ao
problema descrito na etapa 1?

## Como a validação foi feita

Não houve acesso a envolvidos reais (decisão D02). Por isso a validação foi feita contra os próprios registros da
análise, em três conferências:

1. **Cobertura das necessidades.** Para cada NEC, conferimos se existe ao menos um requisito que a atende, e se existe
   algum requisito sem necessidade, decisão ou interface de origem. O resultado está nas matrizes de rastreabilidade.
2. **Peso da evidência.** Conferimos se algum requisito Must se apoia só em hipótese. Quando isso acontece, a prioridade
   foi justificada por risco ou dependência, e não pela necessidade em si (regra DA01).
3. **Correspondência com o problema.** Comparamos o objetivo do sistema (etapa 1) com o que ficou como Must nos dois
   módulos: registrar, validar e consultar avistamentos; reportar, encaminhar, avaliar e acompanhar encalhes.

## Resultado

| Pergunta | Módulo A — Avistamentos | Módulo B — Encalhes |
|---|---|---|
| Toda necessidade tem requisito? | Sim. NEC-A08 só em parte: a proteção de dados depende dos RNF de segurança do Módulo B | Sim. NEC-B04, NEC-B07 e NEC-B09 só em parte, por dependerem de cobertura, de INT-01 e de perfis de acesso |
| Há requisito sem origem? | Não. RF-A06 vem de interface (INT-01) e decisão, não de uma necessidade | Não. Os 12 RF, 6 RNF e 9 RN têm origem identificada |
| Necessidades sustentadas só por hipótese | NEC-A01, A02, A05 e A09 (HIP) | NEC-B07 e NEC-B08 (HIP) |
| Requisitos retirados ou adiados | RF-A13 (duplicidade) retirado após DEF-A05 | RF-B07 (retorno a Avistamentos) como Could |
| O núcleo Must responde ao problema? | Sim: registro com dados mínimos, fila de validação, decisão do validador, consulta e proteção de localização sensível | Sim: aviso sem cadastro, encaminhamento com aceite, triagem que separa relato de avaliação, acompanhamento e encerramento |

## Limites da validação

- Nenhuma necessidade foi confirmada por um observador, validador ou equipe de resposta real. Os valores numéricos dos
  RNF (tempos, disponibilidade, volume) são propostas da equipe com justificativa, sem medição em campo.
- O enunciado prevê revisão por pares feita por outra equipe "quando possível". Ela não foi realizada; a única revisão
  externa ao autor de cada módulo foi a auditoria cruzada entre os dois integrantes.
- A auditoria do Módulo B (DEF-B01 a DEF-B15) não recebeu resposta do autor dentro do prazo. Os defeitos continuam
  abertos e estão listados como estão, incluindo os dois de consequência alta (DEF-B01 e DEF-B02).
- Os pontos que exigiam decisão em dupla (DEF-A02, DEF-A07, a confirmação de D03 e o detalhamento de INT-01) não
  foram fechados.
- Os dois módulos e parte das auditorias foram redigidos com apoio de ferramentas de IA (Apêndice C). Isso reduz a
  independência entre quem escreveu e quem revisou, e por isso cada evidência de defeito foi conferida nos arquivos.

## O que precisaria ser confirmado em situação real

- Com observadores: se o cadastro obrigatório em Avistamentos (DEC-A05) afasta quem registra, e qual retorno eles
  esperam e em quanto tempo (DUV05, DUV08).
- Com validadores e pesquisadores: o mínimo de informação para validar (DUV06), o volume de registros esperado e o que
  conta como localização sensível (DUV04).
- Com equipes de resposta e coordenações: quais dados bastam para iniciar a triagem (DUV10), quem assume avisos fora
  da cobertura (DUV09) e como tratam avisos repetidos (DUV07).
