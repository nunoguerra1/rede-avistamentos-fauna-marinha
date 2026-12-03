"""Gera o documento final em PDF a partir dos arquivos .md do repositório.

Uso:  python entrega/gerar_pdf.py
Requer: pip install markdown pypdf  e o Microsoft Edge (ou Chrome) instalado.
"""
import html
import os
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
from pypdf import PdfReader

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"
SAIDA = RAIZ / "entrega" / "Rede-Fauna-Marinha-Documento-Final.pdf"
NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

IDENTIFICACAO = {
    "instituicao": "Universidade Tecnológica Federal do Paraná",
    "campus": "Campus Cornélio Procópio",
    "curso": "Análise e Desenvolvimento de Sistemas",
    "integrantes": [("Nuno Guerra", "2706504"), ("José Luiz", "2564432")],
    "repositorio": "https://github.com/nunoguerra1/rede-avistamentos-fauna-marinha",
    "titulo": "Rede de Registro de Avistamentos e Encalhes de Fauna Marinha",
    "subtitulo": "Especificação, modelagem e validação de requisitos de software",
    "disciplina": "Requisitos de Software",
    "projeto": "Projeto Integrador “Do Requisito ao Modelo”",
    "professora": "Prof.ª Eduarda Maganha de Almeida",
    "cidade": "Cornélio Procópio",
    "data": "3 de dezembro de 2026",
    "ano": "2026",
}


# ---------------------------------------------------------------- leitura dos .md

def ler(rel):
    return (RAIZ / rel).read_text(encoding="utf-8")


def sem_titulo(md):
    """Remove o H1 e o bloco de metadados (Autor/Auditor/Status) do topo do arquivo."""
    linhas = md.splitlines()
    saida, no_meta = [], False
    for i, l in enumerate(linhas):
        if l.startswith("# ") and not any(x.startswith("# ") for x in linhas[:i]):
            continue
        if re.match(r">\s*(Autor|Auditor):", l):
            no_meta = True
            continue
        if no_meta and l.startswith(">"):
            resto = l.lstrip("> ").strip()
            if resto.startswith("Base:"):
                saida.append(resto)
            continue
        no_meta = False
        if l.startswith("> "):
            l = l[2:]
        saida.append(l)
    return "\n".join(saida).strip("\n")


def secoes(md):
    """Divide um .md (já sem H1) nas seções de nível 2. Retorna [(titulo, texto_completo)]."""
    partes, atual, titulo = [], [], None
    for l in md.splitlines():
        if l.startswith("## "):
            if atual:
                partes.append((titulo, "\n".join(atual)))
            titulo, atual = l[3:].strip(), [l]
        else:
            atual.append(l)
    if atual:
        partes.append((titulo, "\n".join(atual)))
    return partes


def tit_limpo(t):
    return re.sub(r"^\d+(\.\d+)*\.?\s+", "", t or "")


def filtrar(md, tirar=(), manter=None):
    out = []
    for t, txt in secoes(md):
        tl = tit_limpo(t)
        if t is not None and any(tl.startswith(x) for x in tirar):
            continue
        if manter is not None and t is not None and not any(tl.startswith(x) for x in manter):
            continue
        if manter is not None and t is None:
            continue
        out.append(txt)
    return "\n\n".join(out)


def rebaixar(md, nivel):
    """Ajusta os títulos: '## X' passa a ter `nivel` cerquilhas, e assim por diante."""
    def f(m):
        n = len(m.group(1)) - 2 + nivel
        return "#" * n + " " + tit_limpo(m.group(2))
    return re.sub(r"^(#{2,6})\s+(.*)$", f, md, flags=re.M)


def bloco(rel, nivel, **kw):
    md = sem_titulo(ler(rel))
    if kw:
        md = filtrar(md, **kw)
    return rebaixar(md, nivel)


# ---------------------------------------------------------------- limpeza de texto de repositório

def nome_do_caminho(p):
    p = p.strip()
    if "PLANO-DE-PRS" in p:
        return "plano de trabalho"
    if "reunioes" in p:
        return "registro de reuniões (Apêndice B)"
    if "09-uso-de-ia" in p:
        return "declaração de uso de IA (Apêndice C)"
    if "referencias" in p:
        return "referências"
    if "glossario" in p:
        return "glossário"
    if "criterios" in p:
        return "critérios de revisão"
    if "registro-de-correcoes" in p:
        return "registro de correções"
    if "auditoria-modulo-a" in p:
        return "auditoria do Módulo A"
    if "auditoria-modulo-b" in p:
        return "auditoria do Módulo B"
    if "08-auditoria" in p:
        return "auditoria"
    if "consolidado" in p:
        return "consolidação MoSCoW"
    if "casos-de-uso-modulo-a" in p:
        return "diagrama do Módulo A"
    if "casos-de-uso-modulo-b" in p:
        return "diagrama do Módulo B"
    if "casos-de-uso.p" in p or p.startswith("diagramas"):
        return "diagrama integrado"
    if "01-contexto" in p or p.rstrip("/").endswith("docs/01"):
        return "etapa 1"
    m = re.search(r"0(\d)-[^/]*(?:/(?:\.\.\./)?(modulo-[ab]))?", p)
    if m:
        txt = f"etapa {m.group(1)}"
        if m.group(2):
            txt += f" do Módulo {m.group(2)[-1].upper()}"
        return txt
    return p


def limpar(md):
    # frases que só fazem sentido dentro do repositório
    md = re.sub(r"Fonte editável: diagramas/src/[\w.-]+\.puml\.\s*", "", md)
    md = md.replace("(`docs/02-.../modulo-a.md`)", "(etapa 2)")
    md = re.sub(r"\s*\(diagramas/export/[\w.-]+\.png\)", "", md)
    # links internos viram texto; links externos ficam
    md = re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?:)[^)]*\)", r"\1", md)
    # em papel o link precisa aparecer por extenso
    md = re.sub(r"\[([^\]]+)\]\((https?:[^)\s]+)\)", r"\1. Disponível em: \2", md)
    # toda URL vira link, para poder quebrar a linha (senão o navegador reduz a página inteira)
    md = re.sub(r"(?<![<(])(https?://[^\s<>|]+?)([.,;]?(?=\s|$|\|))", r"<\1>\2", md, flags=re.M)
    # caminhos em código viram nome legível
    caminho = re.compile(r"docs/|diagramas/|\.md|\.puml|\.png|PLANO-DE-PRS")
    md = re.sub(r"`([^`\n]+)`",
                lambda m: nome_do_caminho(m.group(1)) if caminho.search(m.group(1)) else m.group(1), md)
    md = md.replace("`", "").replace("de plano de trabalho", "do plano de trabalho")
    return md


# ---------------------------------------------------------------- figuras

def tamanho_png(caminho):
    with open(caminho, "rb") as f:
        cab = f.read(24)
    return struct.unpack(">II", cab[16:24])


CONT_FIG = [0]


def figuras(md):
    def f(m):
        CONT_FIG[0] += 1
        alt, rel = m.group(1), m.group(2)
        arq = (RAIZ / re.sub(r"^(\.\./)+", "", rel)).resolve()
        w, h = tamanho_png(arq)
        return (f'\n<figure class="diagrama"><figcaption>Figura {CONT_FIG[0]} – {html.escape(alt)}</figcaption>'
                f'<img src="{arq.as_uri()}" data-w="{w}" data-h="{h}">'
                f'<p class="fonte">Fonte: elaborado pela equipe (PlantUML).</p></figure>\n')
    return re.sub(r"!\[([^\]]*)\]\(([^)]+\.png)\)", f, md)


# ---------------------------------------------------------------- montagem (versão resumida)
# As tabelas são extraídas dos .md do repositório; o texto em volta é resumido.

def capitulo(titulo, corpo, numerado=True, quebra=False):
    attrs = []
    if not numerado:
        attrs.append(".semnum")
    if quebra:
        attrs.append(".quebra")
    a = " {" + " ".join(attrs) + "}" if attrs else ""
    return f"# {titulo}{a}\n\n{corpo}\n\n"


def secao(titulo, corpo, nivel=2):
    return f"{'#' * nivel} {titulo}\n\n{corpo}\n\n"


def tabela(rel, titulo, n=1):
    """Lê a n-ésima tabela markdown depois do título que contém `titulo`. Devolve (cabeçalho, linhas)."""
    linhas = ler(rel).splitlines()
    i = next(k for k, l in enumerate(linhas) if l.startswith("#") and titulo in l)
    achadas = 0
    while i < len(linhas):
        if linhas[i].startswith("|"):
            achadas += 1
            bloco_t = []
            while i < len(linhas) and linhas[i].startswith("|"):
                bloco_t.append(linhas[i])
                i += 1
            if achadas == n:
                cel = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
                return cel(bloco_t[0]), [cel(l) for l in bloco_t[2:]]
        i += 1
    raise ValueError(f"tabela não encontrada: {rel} / {titulo}")


def md_tabela(cab, linhas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(l) + " |" for l in linhas]
    return "\n".join(out) + "\n"


def colunas(cab, linhas, nomes):
    idx = [next(i for i, c in enumerate(cab) if c.startswith(n)) for n in nomes]
    return [[l[i] for i in idx] for l in linhas]


def expandir(ids):
    """'RN-A01 a RN-A03, RN-A05' -> ['RN-A01', 'RN-A02', 'RN-A03', 'RN-A05']"""
    out = []
    for parte in re.split(r",\s*", ids):
        m = re.match(r"([A-Z]+-[AB])(\d+) a [A-Z]+-[AB](\d+)", parte)
        if m:
            out += [f"{m.group(1)}{k:02d}" for k in range(int(m.group(2)), int(m.group(3)) + 1)]
        else:
            out.append(parte.strip())
    return out


def prioridades(rel):
    pr = {}
    for t in ("Priorização dos RF", "Priorização dos RNF"):
        _, linhas = tabela(rel, t)
        for l in linhas:
            for i in expandir(l[0]):
                pr[i] = l[1]
    return pr


def refs(txt):
    vistos = []
    for r in re.findall(r"\b(RA?\d+|RB\d+)\b", txt):
        if r not in vistos:
            vistos.append(r)
    return ", ".join(vistos)


def subsecao(rel, prefixo):
    """Texto de uma subseção '### prefixo...' até o próximo título de nível 2 ou 3."""
    linhas = ler(rel).splitlines()
    i = next(k for k, l in enumerate(linhas) if l.startswith("### " + prefixo))
    j = next((k for k in range(i + 1, len(linhas)) if linhas[k].startswith(("## ", "### "))), len(linhas))
    return "\n".join(linhas[i + 1:j]).strip()


REQ = "docs/04-requisitos/"
PRI = "docs/05-priorizacao-e-conflitos/"


def tab_requisitos(mod, tipo):
    arq = f"{REQ}modulo-{mod}.md"
    pr = prioridades(f"{PRI}modulo-{mod}.md")
    if tipo == "RF":
        cab, ls = tabela(arq, "Requisitos funcionais")
        ls = colunas(cab, ls, ["ID", "Descrição", "Origem", "Critério"])
        return md_tabela(["ID", "Descrição", "Origem", "Critério de aceitação", "Prior."],
                         [l + [pr.get(l[0], "—")] for l in ls])
    if tipo == "RNF":
        cab, ls = tabela(arq, "Requisitos não funcionais")
        ls = colunas(cab, ls, ["ID", "Categoria", "Descrição", "Origem", "Critério"])
        return md_tabela(["ID", "Categoria", "Descrição", "Origem", "Critério de verificação", "Prior."],
                         [l + [pr.get(l[0], "—")] for l in ls])
    cab, ls = tabela(arq, "Regras de negócio")
    ls = colunas(cab, ls, ["ID", "Regra", "Origem"])
    return md_tabela(["ID", "Regra", "Origem", "Prior."], [l + [pr.get(l[0], "—")] for l in ls])


def tab_decisoes():
    linhas = []
    for mod in "ab":
        cab, ls = tabela(f"{REQ}modulo-{mod}.md", "Decisões que fundamentam")
        linhas += colunas(cab, ls, ["ID", "Decisão", "Resolve"])
    return md_tabela(["ID", "Decisão", "Resolve"], linhas)


def tab_envolvidos():
    cab, a = tabela("docs/02-envolvidos-e-elicitacao/modulo-a.md", "Envolvidos do Módulo A")
    a = colunas(cab, a, ["ID", "Envolvido", "Papel", "Necessidade"])
    cab, b = tabela("docs/02-envolvidos-e-elicitacao/modulo-b.md", "Envolvidos do Módulo de Encalhes")
    b = colunas(cab, b, ["ID", "Envolvido", "Responsabilidade", "Necessidade"])
    linhas = [l[:1] + [l[1]] + [l[2]] + ["A" + (", B" if l[0] in ("ENV01", "ENV05") else "")] + [l[3]] for l in a]
    linhas += [l[:3] + ["B"] + [l[3]] for l in b if l[0].startswith("ENV-B")]
    return md_tabela(["ID", "Envolvido", "Papel", "Módulo", "Necessidade principal"], linhas)


def tab_achados():
    cab, a = tabela("docs/02-envolvidos-e-elicitacao/modulo-a.md", "Registro do que foi realmente levantado")
    a = [[l[0], l[1], l[2]] for l in colunas(cab, a, ["ID", "Achado", "Fonte"])]
    cab, b = tabela("docs/02-envolvidos-e-elicitacao/modulo-b.md", "Registro dos achados documentais")
    b = [[l[0], re.sub(r"^\[(FATO|INFERÊNCIA)\]\s*", "", l[1]), refs(l[2])]
         for l in colunas(cab, b, ["ID", "Achado", "Fonte"])]
    return md_tabela(["ID", "Achado", "Fonte"], a + b)


def tab_necessidades(mod):
    cab, ls = tabela(f"docs/03-necessidades/modulo-{mod}.md", "Necessidades")
    return md_tabela(["ID", "Necessidade (o que e por quê)", "Envolvido", "Evid."],
                     colunas(cab, ls, ["ID", "Necessidade", "Envolvido", "Evidência"]))


def tab_restricoes():
    linhas = []
    for mod in "ab":
        cab, ls = tabela(f"docs/03-necessidades/modulo-{mod}.md", "Restrições")
        linhas += colunas(cab, ls, ["ID", "Restrição", "Origem"])
    return md_tabela(["ID", "Restrição", "Origem"], linhas)


def tab_catalogo(mod):
    cab, ls = tabela(f"docs/06-casos-de-uso/modulo-{mod}.md", "Catálogo de casos de uso")
    return md_tabela(["UC", "Nome", "Atores", "Requisitos", "Regras"],
                     colunas(cab, ls, ["UC", "Nome", "Atores", "Requisitos", "Regras"]))


def tab_rastreabilidade(mod):
    cab, ls = tabela(f"docs/07-rastreabilidade/modulo-{mod}.md", "Matriz: necessidade")
    ls = colunas(cab, ls, ["Necessidade", "Requisitos funcionais", "RNF", "Regras", "Casos de uso", "Situação"])
    for l in ls:
        l[0] = l[0].split("·")[0].strip()
    return md_tabela(["NEC", "RF", "RNF", "RN", "UC", "Situação da revisão"], ls)


TITULOS_BAIXA = {
    "DEF-A09": "RF-A09 sem canal de retorno e com prazo sem justificativa; diverge de UC-A09",
    "DEF-A10": "RF-A05 reaproveita um \"local de partida\" que não existe no registro",
    "DEF-A11": "Fluxos de UC-A01 e UC-A07 acionam casos de uso sem relação no diagrama",
    "DEF-A12": "NEC-A05 cita T2, não aplicada; NEC-A11 com nível DOC sem sustentação",
    "DEF-A13": "RNF-A04 sem referência ao WCAG; justificativa do volume de RNF-A05 imprecisa",
    "DEF-A14": "Decisões da etapa 5 sem indicar a pendência; MoSCoW diferente do Módulo B",
    "DEF-A15": "Nenhum requisito trata correção ou exclusão de dados pelo titular (LGPD)",
    "DEF-B08": "Encerramento exige caso \"sem providências pendentes\", conceito não definido",
    "DEF-B09": "Situações usadas em RF-B03/B04 não estão entre as de RN-B04",
    "DEF-B10": "DEC-B01 a B03 dizem resolver DUV01 a DUV03, que o texto mantém abertas",
    "DEF-B11": "Texto cita ACH-B01 a B08, mas a tabela vai até ACH-B11",
    "DEF-B12": "NEC-B07 cita T2 e T3 como origem, técnicas não aplicadas",
    "DEF-B13": "Fluxos de UC-B05 acionam casos de uso sem relação no diagrama",
    "DEF-B14": "INT-01 definido em dois arquivos com textos diferentes",
    "DEF-B15": "Coluna \"Decisão\" traz \"Recomendar (c)\" sem dizer se foi decidido",
}


def defeitos(mod):
    arq = f"docs/08-auditoria/auditoria-modulo-{mod}.md"
    linhas_arq = ler(arq).splitlines()
    titulos = {m.group(1): m.group(2) for l in linhas_arq if (m := re.match(r"### (DEF-\w+) · (.*)", l))}
    cab, resumo = tabela(arq, "Resumo dos defeitos")
    crit = {l[0]: (l[2], l[3]) for l in resumo if l[0] in titulos}
    cab, baixa = tabela(arq, "Defeitos de consequência baixa")
    for l in colunas(cab, baixa, ["Código", "Critério"]):
        crit[l[0]] = (l[1], "Baixa")
        titulos[l[0]] = TITULOS_BAIXA[l[0]]
    return titulos, crit


def tab_defeitos_a():
    titulos, crit = defeitos("a")
    cab, reg = tabela("docs/08-auditoria/registro-de-correcoes.md", "Módulo A")
    reg = {l[0]: l for l in reg}
    linhas = []
    for d in titulos:
        r = reg[d]
        linhas.append([d, titulos[d], crit[d][0], crit[d][1], f"{r[1]}. {r[2]}", r[4]])
    return md_tabela(["DEF", "Problema encontrado", "Critério", "Cons.", "Decisão do autor", "Situação final"], linhas)


def tab_defeitos_b():
    titulos, crit = defeitos("b")
    linhas = []
    for d in titulos:
        sit = ("Resolvido na correção conjunta do glossário; falta o registro do autor" if d == "DEF-B04"
               else "Aberto: sem resposta do autor")
        linhas.append([d, titulos[d], crit[d][0], crit[d][1], sit])
    return md_tabela(["DEF", "Problema encontrado", "Critério", "Cons.", "Situação final"], linhas)


def exemplo_defeito(mod, codigo):
    txt = subsecao(f"docs/08-auditoria/auditoria-modulo-{mod}.md", codigo)
    return txt


def descricao_uc(mod, uc):
    md = sem_titulo(ler(f"docs/06-casos-de-uso/modulo-{mod}.md"))
    return rebaixar(filtrar(md, manter=(f"Descrição textual: {uc}",)), 3)


def referencias():
    gerais = sem_titulo(ler("docs/referencias.md"))
    a = filtrar(sem_titulo(ler("docs/02-envolvidos-e-elicitacao/modulo-a.md")), manter=("Referências",))
    a = re.sub(r"^## .*$", "", a, flags=re.M).strip()
    b = filtrar(sem_titulo(ler("docs/02-envolvidos-e-elicitacao/modulo-b.md")), manter=("Referências",))
    b = b.split("### Referências específicas de Encalhes", 1)[1].strip()
    return (secao("Referências compartilhadas", gerais)
            + secao("Referências do Módulo A — Avistamentos", a)
            + secao("Referências do Módulo B — Encalhes", b))


def documento():
    p = []
    i = IDENTIFICACAO

    # 1 ---------------------------------------------------------------- introdução
    p.append(capitulo("Introdução", f"""
Este documento reúne a especificação de requisitos da Rede de Registro de Avistamentos e Encalhes de Fauna Marinha,
elaborada no {i['projeto']}. O trabalho não inclui implementação: o que se entrega é a descrição do problema, o registro
da elicitação, os requisitos, os modelos de casos de uso e a verificação e validação desses artefatos.

Esta é a versão consolidada para entrega. Para caber em um documento de leitura, as tabelas trazem as colunas
essenciais de cada artefato. As versões completas de cada etapa (justificativas de prioridade, descrições adicionais de
casos de uso, a ficha detalhada de cada defeito) estão no repositório do projeto: <{i['repositorio']}>.

{secao("Equipe e organização", md_tabela(["Integrante", "RA", "Módulo", "Responsabilidade"], [
        [i["integrantes"][0][0], i["integrantes"][0][1], "A — Avistamentos", "Registro, validação e consulta de avistamentos; auditoria do Módulo B"],
        [i["integrantes"][1][0], i["integrantes"][1][1], "B — Encalhes", "Reporte, encaminhamento e acompanhamento de encalhes; auditoria do Módulo A"],
    ]) + '''
A equipe tem dois integrantes. O sistema foi dividido em dois módulos que se tocam em um único ponto, a
passagem de um animal avistado em terra para o fluxo de encalhes (interface INT-01). Nuno Guerra respondeu pelo Módulo A
(Avistamentos) e auditou o Módulo B; José Luiz respondeu pelo Módulo B (Encalhes) e auditou o Módulo A. Com só duas
pessoas, cada integrante acumulou no próprio módulo os papéis sugeridos no enunciado (elicitação, especificação,
modelagem e revisão); contexto, glossário, priorização consolidada e diagramas foram tratados em conjunto. Cada etapa
entrou no repositório por um pull request revisado pelo outro integrante. Reuniões e decisões estão no Apêndice B.''')}
{secao("Convenção de identificadores", '''Os identificadores levam o prefixo do módulo: RF-A01 é o primeiro requisito funcional de Avistamentos e RF-B01 o de
Encalhes. Prefixos usados: ENV (envolvido), T (técnica de elicitação), ACH (achado documental), HIP (hipótese),
DUV (dúvida), NEC (necessidade), RES (restrição), CON (conflito), INT (interface entre módulos), D, DA e DEC (decisões da
equipe, de análise e de especificação), RF, RNF e RN (requisito funcional, não funcional e regra de negócio), UC (caso de
uso) e DEF (defeito da auditoria). Referências: R (compartilhadas), RA (Módulo A) e RB (Módulo B).

Cada necessidade traz o nível de evidência que a sustenta: **DOC** (dita em fonte documental), **INF** (inferida das
fontes), **HIP** (hipótese da equipe) ou **CONF** (confirmada por envolvido real). As prioridades usam MoSCoW: Must
(essencial), Should (importante), Could (desejável) e Won't (fora desta versão).''')}
{secao("Glossário", md_tabela(["Termo", "Definição"], tabela("docs/glossario.md", "Glossário")[1]))}
""".strip()))

    # 2 ---------------------------------------------------------------- contexto
    ctx = sem_titulo(ler("docs/01-contexto-e-escopo.md"))
    p.append(capitulo("Contextualização do problema",
                      rebaixar(filtrar(ctx, tirar=("Hipóteses iniciais",)), 2)))

    # 3 ---------------------------------------------------------------- elicitação
    cen = ler("docs/02-envolvidos-e-elicitacao/modulo-b.md").split("**Cenário hipotético.**", 1)[1]
    cen = "**Cenário hipotético (Módulo B).**" + cen.split("\n\n", 1)[0]
    p.append(capitulo("Envolvidos e elicitação", f"""
{secao("Declaração sobre a elicitação", '''A equipe não teve acesso a usuários reais do sistema (observadores, validadores, equipes de resposta), e os
integrantes não moram no litoral. Por isso a elicitação realizada foi **documental**: artigos, relatórios, normas e
notícias, todos citados. Questionário e entrevista foram preparados, mas **não foram aplicados** (decisão D02, de
28/11/2026); os roteiros estão no Apêndice A. Para completar a análise, usamos um cenário contextualizado declarado como
hipotético. Nenhuma entrevista, observação ou validação que não aconteceu é apresentada como real.''')}
{secao("Envolvidos", tab_envolvidos())}
{secao("Técnicas de elicitação", md_tabela(["ID", "Técnica", "Envolvidos", "Situação", "Limitação"], [
        ["T1", "Análise documental", "Todos", "Realizada nos dois módulos (26 e 28/11/2026)", "Fontes secundárias; poucas regiões (Sul, Sudeste e Bacia Potiguar)"],
        ["T2", "Questionário curto para observadores e notificantes", "ENV01, ENV03", "Não aplicada (D02)", "Dependeria de amostra por conveniência"],
        ["T3", "Entrevista com validador ou equipe de resposta", "ENV04, ENV05, ENV-B01, ENV-B02", "Não aplicada (D02)", "Dependeria de resposta de terceiros"],
        ["T4", "Cenário contextualizado declarado", "ENV01, ENV-B01, ENV-B02", "Realizada como exercício", "Não gera evidência real"],
    ]) + "\n" + cen)}
{secao("Registro dos achados documentais", "ACH01 a ACH05 vêm do Módulo A e ACH-B01 a ACH-B11 do Módulo B. As fontes estão na seção Referências.\n\n" + tab_achados())}
{secao("Situação das hipóteses", md_tabela(["Hipótese", "Situação após a análise documental"], [
        ["HIP01 · O cidadão não tem um canal único e simples", "Não confirmada. As fontes mostram canais regionais diferentes (ACH-B01, ACH-B07), mas não provam a dificuldade de encontrá-los"],
        ["HIP02 · Avistamentos ficam dispersos e sem padronização", "Parcialmente sustentada: há circulação em grupos de mensagem (ACH05); falta evidência de falta de padronização"],
        ["HIP03 · Informação incompleta atrasa o atendimento", "Sustentação indireta: as fontes mostram a utilidade de local e imagens (ACH-B02, ACH-B03), mas não medem atraso"],
        ["HIP04 · Registros de cidadãos têm qualidade variável", "Não confirmada. O SIMBA filtra inconsistências [R7], mas sem separar registros de cidadãos"],
        ["HIP05 a HIP08 (novas, etapa 3)", "Registro em campo com conexão instável, desistência por excesso de dados, duplicidade do mesmo animal e aviso sem destino fora da cobertura. Todas a confirmar por T2 e T3"],
    ]))}
{secao("Limitações", '''Nenhuma fala de usuário real foi coletada. As fontes cobrem poucas regiões, e parte delas trata só de cetáceos ou de
fauna oleada. Em 28/11/2026, algumas fontes do Módulo B (RB1, RB8) retornaram erro 404 e outras (R4, RB4, RB9) erro 403
no acesso direto; nesses casos só os trechos indexados foram conferidos. O acesso direto ao SIMBA foi bloqueado. Por
tudo isso, nenhuma necessidade chegou ao nível CONF.''')}
""".strip()))

    # 4 ---------------------------------------------------------------- necessidades
    p.append(capitulo("Análise das necessidades", f"""
As informações da etapa anterior foram agrupadas e reescritas como necessidades: o que o envolvido precisa e por quê,
sem citar tela, botão ou tecnologia (decisão DA02). Necessidades de nível HIP e INF ficam registradas, mas não são
tratadas como confirmadas na priorização (DA01).

{secao("Necessidades do Módulo A — Avistamentos", tab_necessidades("a"))}
{secao("Necessidades do Módulo B — Encalhes", tab_necessidades("b"))}
{secao("Restrições", tab_restricoes())}
{secao("Dúvidas", md_tabela(["Dúvida", "Situação"], [
        ["DUV01 · Grupos de fauna", "Resolvida provisoriamente: cetáceos e tartarugas marinhas (DEC-A01, DEC-B01)"],
        ["DUV02 · Região de cobertura", "Resolvida provisoriamente: litoral brasileiro; atendimento conforme a cobertura de cada equipe (DEC-A02, DEC-B02)"],
        ["DUV03 · Validadores e instituições", "Resolvida provisoriamente (DEC-A03, DEC-B03); nenhuma instituição real foi consultada"],
        ["DUV04 · Dados pessoais e localização sensível", "Parcial: RN-A09, RN-A10, RF-A19 e RNF-B01 a B04; perfis de acesso e retenção em aberto"],
        ["DUV05 · Identificação de quem registra", "Decidida por módulo: cadastro obrigatório em Avistamentos (DEC-A05), aviso sem cadastro em Encalhes (DEC-B05)"],
        ["DUV06 · Foto ou vídeo obrigatório", "Mídia opcional nos dois módulos (DEC-A06, DEC-B06)"],
        ["DUV07 · Registros duplicados", "Aberta em A (RF-A13 retirado); em B, vínculo avaliado pela equipe (DEC-B09), critérios a definir"],
        ["DUV08 · Prazo do retorno a quem registrou", "Aberta"],
        ["DUV09 · Quem assume aviso fora da cobertura", "Aberta; a coordenação responde até o primeiro aceite (RN-B03)"],
        ["DUV10 · Mínimo para iniciar a triagem", "Proposta: local e descrição (DEC-B06, RN-B01); a confirmar com equipes"],
    ]))}
{secao("Conflitos entre necessidades", "Cada conflito foi analisado com alternativas na etapa de priorização. A tabela traz a alternativa adotada.\n\n" + md_tabela(["ID", "Tensão", "Decisão adotada", "Pendência"], [
        ["CON-A01", "Registrar rápido (NEC-A02) x dados mínimos para validar (NEC-A03)", "Obrigatórios só local, data e hora e grupo de fauna (RN-A04)", "Confirmar o mínimo com um validador real"],
        ["CON-A02", "Consultar por local (NEC-A10) x proteger localização sensível (NEC-A08)", "Precisão reduzida ao município em registros sensíveis (RN-A10, RF-A19)", "Perfis autorizados a alinhar com RNF-B03"],
        ["CON-A03", "Registro sem atrito (NEC-A01) x conhecer quem contribui (NEC-A11)", "Cadastro obrigatório, com nome e e-mail ocultos na consulta (RF-A07, RN-A09)", "Custo: possível queda de registros"],
        ["CON-B01", "Aviso fácil (NEC-B02) x dados para avaliar (NEC-B03)", "Exigir local e descrição, aceitar dados aproximados e pedir complemento (RN-B01)", "Mínimo útil (DUV10)"],
        ["CON-B02", "Encaminhar rápido (NEC-B04) x avaliação técnica (NEC-B05)", "Encaminhar como suspeita, registrar aceite e avaliar depois (RN-B02 a RN-B04)", "INT-01 e DUV09"],
        ["CON-B03", "Local preciso para a equipe (NEC-B03) x proteção do local (NEC-B09)", "Precisão só para equipe ou coordenação autorizada; demais veem o município (RNF-B03)", "Critérios de sensibilidade (DUV04)"],
        ["CON-B04", "Retorno ao notificante (NEC-B07) x confidencialidade (NEC-B09)", "Retorno do próprio aviso por comprovante protegido (RF-B11)", "Prazo e conteúdo (DUV08)"],
        ["CON-B05", "Evitar retrabalho (NEC-B08) x preservar relatos (NEC-B05)", "Vincular avisos após avaliação, sem fundir relatos (RF-B08, RN-B05)", "Critérios de comparação (DUV07)"],
    ]))}
{secao("Interface entre os módulos (INT-01)", '''Um animal vivo perto da areia pode ser confundido com um encalhe [R8]. Ficou definido que avistamento é a observação
de um animal livre, sem suspeita de encalhe, e que animal em terra é tratado como suspeita de encalhe. Quando o
observador marca "animal na areia", o registro sai da fila de validação de Avistamentos (RF-A06, RN-A07) e entra em
Encalhes como suspeita, com a origem preservada (RF-B05, RN-B02). Os campos exatos que acompanham o registro ficaram
pendentes (DEF-A07).''')}
""".strip()))

    # 5 ---------------------------------------------------------------- especificação
    p.append(capitulo("Especificação dos requisitos", f"""
Cada requisito tem identificador, origem (necessidade, decisão ou interface) e critério de aceitação ou de
verificação. A coluna "Prior." traz a prioridade MoSCoW. Os valores numéricos dos RNF são propostas da equipe, com a
justificativa registrada no repositório; não vêm de medição com usuários (D02).

{secao("Decisões que fundamentam a especificação", "Decisões tomadas pela equipe para resolver dúvidas da análise. São escolhas, não necessidades confirmadas.\n\n" + tab_decisoes())}
{secao("Módulo A — Avistamentos", secao("Requisitos funcionais", tab_requisitos("a", "RF"), 3) + secao("Requisitos não funcionais", tab_requisitos("a", "RNF"), 3) + secao("Regras de negócio", tab_requisitos("a", "RN"), 3))}
{secao("Módulo B — Encalhes", secao("Requisitos funcionais", tab_requisitos("b", "RF"), 3) + secao("Requisitos não funcionais", "RNF-B01 a RNF-B04 são compartilhados pelos dois módulos e complementam RN-A09, RN-A10 e RF-A19.\n\n" + tab_requisitos("b", "RNF"), 3) + secao("Regras de negócio", tab_requisitos("b", "RN"), 3))}
{secao("Priorização", '''Os dois módulos usaram MoSCoW com os mesmos critérios, nesta ordem: (1) o item é indispensável ao fluxo central?
(2) outros requisitos dependem dele? (3) que risco a ausência traz (dados incorretos, aviso sem destino, exposição de
dados)? (4) a origem é DOC/INF ou só hipótese? Itens de origem HIP só foram classificados como Must quando o risco ou a
dependência justificava.

''' + md_tabela(["Módulo", "Must", "Should", "Could", "Won't", "Total"], [
        ["Avistamentos (RF, RNF, RN)", "22", "13", "3", "1", "39"],
        ["Encalhes (RF, RNF, RN)", "23", "3", "1", "0", "27"],
        ["**Sistema**", "**45**", "**16**", "**4**", "**1**", "**66**"],
    ]) + '''
O núcleo Must de Avistamentos cobre cadastro, registro, fila e decisão de validação, consulta e proteção de localização;
o de Encalhes cobre reporte, encaminhamento com aceite, triagem, acompanhamento, encerramento e retorno protegido. Ficaram
para depois a sinalização de duplicados em Avistamentos (RF-A13, retirada após a auditoria) e o retorno de Encalhes para
Avistamentos (RF-B07, Could).''')}
""".strip()))

    # 6 ---------------------------------------------------------------- modelagem
    p.append(capitulo("Modelagem", f"""
A modelagem usa o diagrama de casos de uso da UML, um por módulo para manter a legibilidade. Os dois diagramas se ligam
por INT-01: UC-A04 (encaminhar animal em terra) inclui UC-B04 (receber encaminhamento), e os dois aparecem em ambos.
Antes de fechar os diagramas, conferimos: os atores são papéis externos? Cada caso de uso é um objetivo do ator? As
relações de inclusão e extensão estão corretas? Cada caso de uso tem requisito correspondente?

{secao("Módulo A — Avistamentos", '''Decisões de modelagem: operador de turismo e voluntário são tipos de observador (RF-A07), não atores separados; o SIMBA
não aparece como ator porque não há integração técnica nesta versão (RES-A02); anexar mídia e encaminhar animal em
terra estendem o registro, e pedir informação adicional e marcar registro sensível estendem a validação.

''' + tab_catalogo("a") + "\n\n![Diagrama de casos de uso do Módulo A](../../diagramas/export/casos-de-uso-modulo-a.png)\n")}
{secao("Módulo B — Encalhes", '''Decisões de modelagem: o Observador reporta diretamente e consulta o retorno; a Coordenação encaminha e trata avisos sem
destino; a Equipe de resposta aceita, avalia e acompanha os casos; a Instituição de monitoramento consulta o resumo
quando autorizada. UC-B04 existe à parte de UC-B01 porque o aviso direto tem dados mínimos e comprovante próprios,
enquanto o encaminhamento vindo de Avistamentos chega com a origem preservada.

''' + tab_catalogo("b") + "\n\n![Diagrama de casos de uso do Módulo B](../../diagramas/export/casos-de-uso-modulo-b.png)\n")}
{secao("Descrições textuais", "Foram selecionados os casos de uso de entrada de cada módulo.\n\n" + descricao_uc("a", "UC-A01") + "\n\n" + descricao_uc("b", "UC-B01"))}
""".strip()))

    # 7 ---------------------------------------------------------------- rastreabilidade
    p.append(capitulo("Rastreabilidade", f"""
As matrizes relacionam cada necessidade aos requisitos e casos de uso que a atendem, com a situação após a revisão.

{secao("Módulo A — Avistamentos", tab_rastreabilidade("a"))}
{secao("Módulo B — Encalhes", tab_rastreabilidade("b"))}
{secao("Verificações realizadas", '''- **Todo requisito tem origem?** Sim, nos dois módulos. RF-A06 e RF-B05 vêm da interface INT-01, não de uma necessidade.
- **Toda necessidade tem requisito?** Sim. NEC-A08, NEC-B04, NEC-B07 e NEC-B09 são atendidas só em parte, por dependerem de
  perfis de acesso, cobertura das equipes ou do detalhamento de INT-01.
- **Todo caso de uso tem requisito, e todo RF está em um caso de uso?** Sim, exceto RF-A13, retirado desta versão. Os RNF
  são transversais.
- **Lacunas registradas:** a consulta básica de Encalhes e a avaliação de sensibilidade aparecem em critérios, mas não têm
  RF próprio (DEF-B01 e DEF-B02, abertos).''')}
""".strip()))

    # 8 ---------------------------------------------------------------- verificação e validação
    p.append(capitulo("Verificação e validação", f"""
A verificação foi feita por auditoria cruzada: José Luiz auditou o Módulo A e Nuno Guerra auditou o Módulo B, com os
mesmos critérios. Cada defeito foi registrado com localização, critério, evidência, consequência e ação proposta; aqui
aparecem resumidos, com dois exemplos completos. A validação, no fim da seção, compara os requisitos com as
necessidades e com o problema.

{secao("Critérios de revisão", md_tabela(*tabela("docs/08-auditoria/criterios.md", "Critérios de revisão")) + '''
Consequência **alta**: impede verificar ou implementar um requisito Must, ou deixa uma necessidade sem atendimento.
**Média**: inconsistência ou dúvida relevante entre artefatos. **Baixa**: clareza ou padronização. Só foram
registrados defeitos com evidência localizável; quando um artefato atendia ao critério, o resultado também foi registrado.''')}
{secao("Resultado por artefato", '''Nos dois módulos, a elicitação (etapa 2) atendeu aos critérios: separa fato de hipótese e não registra entrevista
inexistente. Necessidades, priorização e rastreabilidade atenderam com defeitos pontuais. A especificação (etapa 4)
concentrou a maior parte dos problemas, principalmente de consistência e verificabilidade, seguida da modelagem.''')}
{secao("Defeitos do Módulo A (auditor: José Luiz)", tab_defeitos_a())}
{secao("Defeitos do Módulo B (auditor: Nuno Guerra)", "O autor do Módulo B não respondeu à auditoria dentro do prazo, e os defeitos seguem abertos. A rastreabilidade do Módulo B foi criada depois da auditoria e não chegou a ser auditada.\n\n" + tab_defeitos_b())}
{secao("Exemplos de registro completo", secao("DEF-A08 · Critério do RNF-A06 inviável", exemplo_defeito("a", "DEF-A08") + "\n\nDecisão do autor: aceito. A meta passou a 10 s para registro sem mídia e 60 s para três fotos de 2 MB a 1 Mbps (48 Mbit em 48 s, com folga para a sobrecarga).", 3) + secao("DEF-B02 · Avaliação de sensibilidade sem requisito funcional", exemplo_defeito("b", "DEF-B02"), 3))}
{secao("Validação", rebaixar(filtrar(sem_titulo(ler("docs/08-auditoria/validacao.md")), tirar=("O que precisaria", "Limites")), 3))}
""".strip()))

    # 9 ---------------------------------------------------------------- considerações finais
    p.append(capitulo("Considerações finais", bloco("docs/10-consideracoes-finais.md", 2)))

    # referências e apêndices ------------------------------------------------
    p.append(capitulo("Referências", referencias(), numerado=False))

    p.append(capitulo("Apêndice A – Roteiros de elicitação", "Roteiros preparados na etapa 2 e não aplicados (D02).\n\n<div class=\"duas\" markdown=\"1\">\n\n"
                      + secao("Questionário para observadores (T2, Módulo A)", subsecao("docs/02-envolvidos-e-elicitacao/modulo-a.md", "4.1"))
                      + secao("Entrevista com validador ou pesquisador (T3, Módulo A)", subsecao("docs/02-envolvidos-e-elicitacao/modulo-a.md", "4.2"))
                      + secao("Questionário para notificantes (T2, Módulo B)", subsecao("docs/02-envolvidos-e-elicitacao/modulo-b.md", "4.2"))
                      + secao("Entrevista com a equipe responsável (T3, Módulo B)", subsecao("docs/02-envolvidos-e-elicitacao/modulo-b.md", "4.3")) + "\n</div>\n",
                      numerado=False))
    p.append(capitulo("Apêndice B – Registro de reuniões e decisões", sem_titulo(ler("registro/reunioes.md")), numerado=False))
    p.append(capitulo("Apêndice C – Uso de ferramentas de inteligência artificial", '''
Ferramentas de IA foram usadas como apoio, com revisão da equipe. Cada uso foi registrado no repositório no momento em
que aconteceu; a tabela resume esse registro.

''' + md_tabela(["Ferramenta", "Finalidade", "Etapas", "Como foi revisado"], [
        ["Claude (Anthropic)", "Estrutura do repositório; pesquisa de fontes; rascunho de contexto, envolvidos, necessidades, requisitos, priorização, casos de uso e rastreabilidade do Módulo A; pré-auditoria dos dois módulos; consolidação final", "1 a 9 (Módulo A e partes compartilhadas)", "Conferência dos fatos nas fontes, da origem de cada requisito e de cada evidência de defeito nos arquivos; revisão cruzada por PR"],
        ["Codex (OpenAI)", "Pesquisa documental, mapa de envolvidos, roteiros, cenário, necessidades, requisitos, priorização, casos de uso, diagrama e rastreabilidade do Módulo B; consolidação MoSCoW", "2 a 7 (Módulo B e consolidação)", "Conferência de achados, links, identificadores, origens e da sintaxe do diagrama; revisão humana com ajustes"],
    ]) + '''
A equipe revisou, adaptou e assume a responsabilidade por todos os artefatos. Como os dois módulos e parte das
auditorias tiveram apoio de IA, a independência entre autor e auditor é limitada; por isso cada evidência de defeito foi
conferida diretamente nos arquivos.''', numerado=False))

    md = "\n\n".join(p)
    md = limpar(md)
    md = figuras(md)
    return md


# ---------------------------------------------------------------- html

def numerar(corpo):
    """Numera h1-h3 (exceto .semnum), cria âncoras e devolve a lista do sumário."""
    cont = [0, 0, 0]
    toc = []
    n_id = [0]

    def f(m):
        nivel, attrs, texto = int(m.group(1)), m.group(2) or "", m.group(3)
        semnum = "semnum" in attrs
        n_id[0] += 1
        hid = f"s{n_id[0]}"
        numero = ""
        if nivel <= 3 and not semnum and not (nivel > 1 and toc and toc_semnum[0]):
            cont[nivel - 1] += 1
            for i in range(nivel, 3):
                cont[i] = 0
            numero = ".".join(str(c) for c in cont[:nivel])
        if nivel == 1:
            toc_semnum[0] = semnum
        if nivel == 1 or (nivel == 2 and not toc_semnum[0]):
            toc.append((nivel, numero, re.sub("<[^>]+>", "", texto), hid))
        num_html = f'<span class="num">{numero}</span> ' if numero else ""
        return f'<h{nivel} id="{hid}"{attrs}>{num_html}{texto}</h{nivel}>'

    toc_semnum = [False]
    corpo = re.sub(r"<h([1-6])((?: [^>]*)?)>(.*?)</h\1>", f, corpo)
    return corpo, toc


CSS = """
@page { size: A4; margin: 2.5cm 2cm 2cm 3cm;
        @bottom-right { content: counter(page); font-family: 'Times New Roman', serif; font-size: 10pt; } }
@page capa { @bottom-right { content: none; } }
body { font-family: 'Times New Roman', Times, serif; font-size: 12pt; line-height: 1.32; color: #000;
       text-align: justify; hyphens: auto; }
.capa { page: capa; height: 24.5cm; display: flex; flex-direction: column; justify-content: space-between;
        text-align: center; text-transform: uppercase; font-weight: bold; break-after: page; }
.capa .meio { text-transform: none; }
.capa .titulo { font-size: 15pt; text-transform: uppercase; margin: 0 0 .6em; }
.capa .sub { font-weight: normal; font-size: 12pt; }
.capa .natureza { font-weight: normal; text-transform: none; margin: 2.2em 0 0 45%; text-align: justify;
                  font-size: 11pt; line-height: 1.3; }
.sumario { break-after: page; }
.sumario h1 { text-align: center; }
.sumario ol { list-style: none; padding: 0; margin: 0; }
.sumario { font-size: 10pt; line-height: 1.12; }
.sumario li { display: flex; align-items: baseline; margin: 0; }
.sumario li.n1 { font-weight: bold; margin-top: .3em; text-transform: uppercase; }
.sumario li.n2 { padding-left: 1.2em; }
.sumario .t { flex: 0 1 auto; }
.sumario .pont { flex: 1 1 auto; border-bottom: 1px dotted #000; margin: 0 .3em .25em; }
.sumario .pg { flex: 0 0 auto; text-align: right; min-width: 1.6em; }
.sumario .num { display: inline-block; min-width: 2.3em; }
h1 { font-size: 13pt; text-transform: uppercase; margin: 0 0 1em; }
h1.quebra { break-before: page; }
h2 { font-size: 12pt; margin: 1.4em 0 .6em; }
h3 { font-size: 12pt; font-weight: bold; font-style: italic; margin: 1.2em 0 .5em; }
h4, h5 { font-size: 12pt; font-weight: normal; text-decoration: underline; margin: 1em 0 .4em; }
h1, h2, h3, h4, h5 { text-align: left; break-after: avoid; }
p { margin: 0 0 .6em; }
ul, ol { margin: 0 0 .7em; padding-left: 1.4em; }
li { margin-bottom: .2em; text-align: left; }
table { width: 100%; border-collapse: collapse; margin: .4em 0 1em; font-size: 8.5pt; line-height: 1.2;
        text-align: left; hyphens: auto; }
th, td { border: 0.6pt solid #000; padding: 2pt 3.5pt; vertical-align: top; }
th { background: #e8e8e8; font-weight: bold; }
tr { break-inside: avoid; }
thead { display: table-header-group; }
figure.diagrama { margin: .8em 0 1.2em; text-align: center; break-inside: avoid; }
figure.diagrama img { max-width: 100%; max-height: 21cm; }
div.duas { columns: 2; column-gap: 1cm; font-size: 11pt; }
div.duas h2 { font-size: 11pt; break-after: avoid; margin-top: .6em; }
figcaption { font-size: 10pt; margin-bottom: .4em; }
p.fonte { font-size: 10pt; text-align: center; margin-top: .3em; }
a { color: #000; text-decoration: none; word-break: break-all; }
strong { font-weight: bold; }
"""


def capa_html():
    i = IDENTIFICACAO
    nomes = "<br>".join(f"{html.escape(n)} — RA {ra}" for n, ra in i["integrantes"])
    return f"""
<section class="capa">
  <div>{html.escape(i['instituicao'])}<br>{html.escape(i['campus'])}<br>{html.escape(i['curso'])}</div>
  <div>{nomes}</div>
  <div class="meio">
    <p class="titulo">{html.escape(i['titulo'])}</p>
    <p class="sub">{html.escape(i['subtitulo'])}</p>
    <p class="natureza">Documento de especificação de requisitos apresentado ao {html.escape(i['projeto'])},
    da disciplina de {html.escape(i['disciplina'])}, como entrega final do projeto.<br><br>
    Professora: {html.escape(i['professora'])}<br><br>
    Repositório do projeto: <a href="{i['repositorio']}">{html.escape(i['repositorio'])}</a></p>
  </div>
  <div>{html.escape(i['cidade'])}<br><span style="font-weight:normal;text-transform:none">{html.escape(i['data'])}</span></div>
</section>"""


def sumario_html(toc, paginas):
    itens = []
    for (nivel, num, texto, hid) in toc:
        pg = paginas.get(hid, "00")
        num_html = f'<span class="num">{num}</span>' if num else ""
        itens.append(f'<li class="n{nivel}"><span class="t">{num_html}<a href="#{hid}">{html.escape(texto)}</a></span>'
                     f'<span class="pont"></span><span class="pg">{pg}</span></li>')
    return '<section class="sumario"><h1>Sumário</h1><ol>' + "".join(itens) + "</ol></section>"


def montar_html(corpo, toc, paginas):
    i = IDENTIFICACAO
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{html.escape(i["titulo"])}</title>'
            f"<style>{CSS}</style></head><body>{capa_html()}{sumario_html(toc, paginas)}{corpo}</body></html>")


# ---------------------------------------------------------------- pdf

def navegador():
    for n in NAVEGADORES:
        if os.path.exists(n):
            return n
    sys.exit("Microsoft Edge ou Google Chrome não encontrado.")


def imprimir(html_txt, destino, tmp):
    arq = Path(tmp) / "documento.html"
    arq.write_text(html_txt, encoding="utf-8")
    subprocess.run([navegador(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={Path(tmp) / 'perfil'}", f"--print-to-pdf={destino}",
                    arq.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


def normal(t):
    return re.sub(r"[^0-9a-zà-ú]", "", t.lower())


def localizar_paginas(pdf, toc):
    textos = [normal(p.extract_text() or "") for p in PdfReader(pdf).pages]
    # o corpo começa na página que tem a primeira frase da introdução (antes disso: capa e sumário)
    marca = normal("Este documento reúne a especificação de requisitos")
    inicio = next(k for k, t in enumerate(textos) if marca in t)
    paginas = {}
    for (nivel, num, texto, hid) in toc:
        alvo = normal((num + " " if num else "") + texto)[:45]
        for k in range(inicio, len(textos)):
            if alvo in textos[k]:
                paginas[hid] = str(k + 1)
                inicio = k
                break
    return paginas


def main():
    md = documento()
    corpo = markdown.markdown(md, extensions=["tables", "attr_list", "sane_lists", "md_in_html"])
    corpo, toc = numerar(corpo)
    with tempfile.TemporaryDirectory() as tmp:
        rasc = Path(tmp) / "rascunho.pdf"
        imprimir(montar_html(corpo, toc, {}), rasc, tmp)
        paginas = localizar_paginas(rasc, toc)
        faltando = [t for (_, _, t, h) in toc if h not in paginas]
        if faltando:
            print("Aviso: títulos sem página encontrada no sumário:", faltando)
        SAIDA.parent.mkdir(exist_ok=True)
        final = montar_html(corpo, toc, paginas)
        imprimir(final, SAIDA, tmp)
        if "--html" in sys.argv:
            (SAIDA.with_suffix(".html")).write_text(final, encoding="utf-8")
    print(f"PDF gerado: {SAIDA} ({len(PdfReader(SAIDA).pages)} páginas)")


if __name__ == "__main__":
    main()
