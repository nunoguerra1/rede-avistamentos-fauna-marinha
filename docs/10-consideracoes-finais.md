# 10 · Considerações finais

## Síntese

Partimos de um problema observado nas fontes: quem primeiro vê um animal marinho, vivo ou encalhado, costuma ser um
morador, pescador ou turista, e o caminho até a equipe certa nem sempre é claro. O sistema proposto é complementar ao
SIMBA e aos PMPs. Ele não substitui o registro técnico; organiza a entrada de informação vinda do público e o fluxo até
quem valida ou atende.

| Artefato | Módulo A — Avistamentos | Módulo B — Encalhes |
|---|---|---|
| Necessidades | 11 (NEC-A01 a A11) | 10 (NEC-B01 a B10) |
| Requisitos funcionais | 19, dos quais 18 nesta versão | 12 |
| Requisitos não funcionais | 9 | 6 |
| Regras de negócio | 11 | 9 |
| Casos de uso | 13, dois descritos em detalhe | 10, dois descritos em detalhe |
| Defeitos apontados na auditoria | 15 (13 resolvidos, 2 pendentes) | 15 (sem resposta do autor) |

Somando os dois módulos, a priorização MoSCoW ficou com 45 itens Must, 16 Should, 4 Could e 1 Won't have this time.

## Limitações

A principal limitação é a elicitação. Não tivemos acesso a observadores, validadores ou equipes de resposta, e nenhum
dos integrantes mora no litoral. Preferimos declarar isso a apresentar entrevistas que não aconteceram. Toda a base
de necessidades vem de análise documental e de um cenário declarado, e por isso nenhuma necessidade foi confirmada
por envolvido real (nível CONF). Os valores dos requisitos não funcionais são propostas justificadas, não medições.

A segunda limitação é de prazo. A auditoria do Módulo A foi respondida e as correções entraram nos artefatos, mas a do
Módulo B ficou sem resposta, e alguns pontos que dependiam de decisão conjunta continuam abertos. Os mais importantes
são a definição de quais perfis veem a localização precisa (DEF-A02 e RNF-B03) e quais dados acompanham um registro
encaminhado de Avistamentos para Encalhes (DEF-A07 e RF-B05). Também não houve revisão por outra equipe.

## Aprendizados

O ponto mais difícil não foi escrever requisitos, foi decidir onde termina um avistamento e começa um encalhe. A
fronteira entre os módulos (INT-01) apareceu já na etapa 3 e voltou em todas as etapas seguintes: no glossário, nas
regras, nos diagramas e na auditoria. Se começássemos de novo, fecharíamos essa definição antes de dividir o trabalho.

A auditoria cruzada mostrou erros que o autor não via. O caso mais claro foi o DEF-A08: a meta de enviar três fotos de
5 MB em 10 segundos a 1 Mbps parecia razoável, mas a conta dá pelo menos 120 segundos. Só quando o outro integrante
refez o cálculo o requisito foi corrigido. Outros defeitos mostraram contradições entre um requisito e uma regra
escritos no mesmo dia, como o status do registro de animal em terra (DEF-A01).

Também aprendemos a separar necessidade de solução. A regra de escrever "o que o envolvido precisa e por quê", sem
citar tela ou tecnologia (DA02), obrigou a voltar às fontes antes de pensar em funcionalidade. E registrar o nível de
evidência de cada necessidade ajudou a não tratar uma hipótese nossa como se fosse um pedido de usuário.

Por fim, o uso de ferramentas de IA acelerou a redação, mas exigiu conferir cada afirmação nas fontes e nos arquivos.
O próprio DEF-A08 nasceu de um rascunho feito com apoio de IA, e na consolidação final ainda havia textos citando
versões antigas de requisitos que já tinham sido corrigidos.

## Trabalhos futuros

- Aplicar o questionário e a entrevista do Apêndice A e reavaliar o nível de evidência das necessidades.
- Responder à auditoria do Módulo B e fechar as decisões conjuntas pendentes.
- Definir o tratamento de duplicidade em Avistamentos (DUV07) e um catálogo de espécies (DEF-A04).
- Especificar a correção e a exclusão de dados pelo próprio observador, previstas na LGPD (DEF-A15).
- Avaliar, com as instituições, a integração técnica com o SIMBA, hoje fora do escopo.
