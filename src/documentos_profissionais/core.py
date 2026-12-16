"""ARA 162 — Documentos Profissionais: núcleo de análise local.

Analisa e-mails, currículos e roteiros de apresentação em português:
métricas de leitura, legibilidade aproximada e um checklist prático por
tipo de documento, com sugestões acionáveis. Tudo determinístico e
offline — nenhum texto sai da máquina.
"""
import re

VERSAO = "1.0.0"
PORTA = 1620
TIPOS = ("email", "curriculo", "apresentacao")


class ErroDocumento(ValueError):
    pass


def _palavras(texto):
    return re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[-'][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)?", texto)


def _frases(texto):
    partes = re.split(r"[.!?…]+(?:\s|$)", texto.strip())
    return [p.strip() for p in partes if len(_palavras(p)) >= 2]


def _silabas(palavra):
    grupos = re.findall(r"[aeiouáéíóúâêôãõàü]+", palavra.lower())
    return max(1, len(grupos))


def metricas(texto):
    palavras = _palavras(texto)
    frases = _frases(texto)
    paragrafos = [p for p in re.split(r"\n\s*\n", texto.strip()) if p.strip()]
    n_pal, n_fra = len(palavras), max(1, len(frases))
    silabas = sum(_silabas(p) for p in palavras)
    # Flesch adaptado ao português (constantes clássicas de Martins et al.)
    flesch = 248.835 - 1.015 * (n_pal / n_fra) - 84.6 * (silabas / max(1, n_pal))
    legibilidade = max(0, min(100, round(flesch)))
    if legibilidade >= 75:
        rotulo = "muito fácil de ler"
    elif legibilidade >= 50:
        rotulo = "fácil de ler"
    elif legibilidade >= 25:
        rotulo = "exige atenção"
    else:
        rotulo = "denso — simplifique"
    longas = [f for f in frases if len(_palavras(f)) > 25]
    return {
        "palavras": n_pal,
        "frases": len(frases),
        "paragrafos": len(paragrafos),
        "media_palavras_por_frase": round(n_pal / n_fra, 1),
        "frases_longas": len(longas),
        "tempo_leitura_seg": max(5, round(n_pal / 3.3)),
        "legibilidade": legibilidade,
        "legibilidade_rotulo": rotulo,
    }


def _item(nome, ok, dica):
    return {"item": nome, "ok": bool(ok), "dica": dica}


def _checklist_email(titulo, texto, m):
    baixo = texto.lower()
    primeiras = " ".join(_frases(texto)[:2]).lower()
    return [
        _item("Assunto claro e específico", 3 <= len(_palavras(titulo)) <= 12,
              "Assunto com 3–12 palavras dizendo o pedido, não só “dúvida”."),
        _item("Saudação presente",
              bool(re.search(r"\b(olá|oi|bom dia|boa tarde|boa noite|prezad[oa])\b", baixo)),
              "Abra com uma saudação curta e o nome da pessoa."),
        _item("Objetivo nas duas primeiras frases",
              bool(re.search(r"\b(escrevo|preciso|solicito|peço|quero|segue|confirmo|proponho)\b", primeiras)),
              "Diga o que você quer logo no começo; contexto vem depois."),
        _item("Chamada para ação explícita",
              bool(re.search(r"\b(pode|consegue|confirma|responda|envie|aprove|agende|retorne)\b[^.?!]*\?", baixo))
              or "por favor" in baixo,
              "Termine pedindo uma ação concreta, com prazo se houver."),
        _item("Despedida cordial",
              bool(re.search(r"\b(obrigad[oa]|atenciosamente|abraço|agradeço|fico à disposição)\b", baixo)),
              "Feche com agradecimento ou despedida breve."),
        _item("Tamanho enxuto (40–250 palavras)", 40 <= m["palavras"] <= 250,
              "E-mail bom se lê em menos de um minuto; corte o resto."),
    ]


def _checklist_curriculo(titulo, texto, m):
    baixo = texto.lower()
    verbos = re.findall(
        r"\b(liderei|construí|reduzi|aumentei|entreguei|automatizei|coordenei|"
        r"desenvolvi|implantei|melhorei|gerenciei|negociei|treinei|lancei)\b", baixo)
    numeros = re.findall(r"\d+(?:[.,]\d+)?\s*(?:%|mil|milhões|usuários|clientes|horas|dias)?", texto)
    return [
        _item("Nome e cargo-alvo no título", len(_palavras(titulo)) >= 2,
              "Título = seu nome + cargo que você busca."),
        _item("Contato visível (e-mail ou telefone)",
              bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", texto))
              or bool(re.search(r"\(?\d{2}\)?\s?9?\d{4}[- ]\d{4}", texto)),
              "E-mail profissional e telefone logo no topo."),
        _item("Experiência descrita", "experiência" in baixo or "experiencia" in baixo,
              "Seção de experiência com empresa, cargo e período."),
        _item("Verbos de ação (3+)", len(set(verbos)) >= 3,
              "“Liderei”, “reduzi”, “entreguei” — mostre o que você fez."),
        _item("Resultados com números (2+)", len(numeros) >= 2,
              "Quantifique: %, prazos, volumes, economia."),
        _item("Habilidades listadas",
              bool(re.search(r"\b(habilidades|competências|ferramentas|tecnologias)\b", baixo)),
              "Liste habilidades relevantes para a vaga, sem encher linguiça."),
        _item("Tamanho de uma página (120–600 palavras)", 120 <= m["palavras"] <= 600,
              "Uma página bem editada vale mais que três genéricas."),
    ]


def _checklist_apresentacao(titulo, texto, m):
    baixo = texto.lower()
    return [
        _item("Título que promete um ganho", len(_palavras(titulo)) >= 3,
              "Título com o benefício, não só o tema."),
        _item("Abertura com problema ou pergunta",
              bool(re.search(r"\b(problema|pergunta|imagine|hoje|desafio)\b", " ".join(_frases(texto)[:2]).lower())),
              "Comece pelo problema do público, não pelo organograma."),
        _item("Roteiro/agenda anunciado",
              bool(re.search(r"\b(agenda|roteiro|nesta apresentação|vamos ver|três pontos)\b", baixo)),
              "Avise o caminho: quem sabe onde está, presta atenção."),
        _item("Exemplo concreto", bool(re.search(r"\b(exemplo|por exemplo|na prática|caso)\b", baixo)),
              "Um exemplo real fixa mais que dez abstrações."),
        _item("Fechamento com próximo passo",
              bool(re.search(r"\b(próximo passo|proposta|decisão|começar|aprovem|piloto)\b", baixo)),
              "Termine pedindo uma decisão ou um próximo passo datado."),
        _item("Roteiro enxuto (80–500 palavras)", 80 <= m["palavras"] <= 500,
              "Roteiro de fala, não texto de slide: frases curtas."),
    ]


_CHECKLISTS = {"email": _checklist_email, "curriculo": _checklist_curriculo,
               "apresentacao": _checklist_apresentacao}


def analisar(documento):
    if not isinstance(documento, dict):
        raise ErroDocumento("o documento precisa ser um objeto JSON")
    tipo = str(documento.get("tipo", "email")).strip().lower()
    if tipo not in TIPOS:
        raise ErroDocumento(f"tipo inválido: {tipo!r} (use email, curriculo ou apresentacao)")
    titulo = str(documento.get("titulo", "")).strip()
    texto = str(documento.get("texto", "")).strip()
    if len(_palavras(texto)) < 5:
        raise ErroDocumento("cole um texto com pelo menos 5 palavras para analisar")
    m = metricas(texto)
    checklist = _CHECKLISTS[tipo](titulo, texto, m)
    cumpridos = sum(1 for i in checklist if i["ok"])
    nota = round(70 * cumpridos / len(checklist) + 30 * m["legibilidade"] / 100)
    sugestoes = [i["dica"] for i in checklist if not i["ok"]]
    if m["frases_longas"]:
        sugestoes.append(f"{m['frases_longas']} frase(s) com mais de 25 palavras: "
                         "quebre em duas para respirar.")
    if m["media_palavras_por_frase"] > 22:
        sugestoes.append("Frases em média longas demais; mire 12–20 palavras por frase.")
    return {
        "tipo": tipo, "titulo": titulo, "nota": nota,
        "checklist": checklist, "checklist_cumpridos": cumpridos,
        "checklist_total": len(checklist), "metricas": m,
        "sugestoes": sugestoes,
    }


def modelo(tipo, tema=""):
    tipo = str(tipo).strip().lower()
    if tipo not in TIPOS:
        raise ErroDocumento(f"tipo inválido: {tipo!r}")
    tema = tema or {"email": "proposta de reunião", "curriculo": "Analista de Dados",
                    "apresentacao": "resultados do trimestre"}[tipo]
    modelos = {
        "email": (f"Assunto: {tema} — decisão até sexta\n\n"
                  "Olá, [nome],\n\nEscrevo para [objetivo em uma frase]. "
                  "[Contexto curto: 2–3 frases com o essencial.]\n\n"
                  "Você pode [ação concreta] até [prazo]? Se preferir, "
                  "proponho [alternativa].\n\nObrigado(a) pela atenção.\n[Seu nome]"),
        "curriculo": (f"[Seu nome] — {tema}\n[email] · [telefone] · [cidade]\n\n"
                      "Resumo: [2 frases: experiência + especialidade + resultado].\n\n"
                      "Experiência\n[Empresa] — [cargo] ([ano]–[ano])\n"
                      "- Liderei [projeto] e reduzi [métrica] em [X]%.\n"
                      "- Entreguei [entrega] para [N] usuários/clientes.\n\n"
                      "Habilidades: [ferramentas e competências da vaga]"),
        "apresentacao": (f"{tema}: o que muda para você\n\n"
                         "Abertura: imagine [problema do público em uma cena].\n"
                         "Agenda: problema, proposta e próximo passo.\n"
                         "Problema: [dados curtos]. Por exemplo, [caso real].\n"
                         "Proposta: [solução em 3 pontos].\n"
                         "Fechamento: proponho um piloto de [prazo]; decisão hoje?"),
    }
    return {"tipo": tipo, "tema": tema, "modelo": modelos[tipo]}


EMAIL_DEMO = {
    "tipo": "email",
    "titulo": "Proposta de piloto — decisão até sexta",
    "texto": ("Olá, Marina. Escrevo para propor um piloto de duas semanas da "
              "nova rotina de relatórios. Hoje a equipe gasta seis horas por "
              "semana montando planilhas à mão, e os números chegam atrasados "
              "para a reunião de segunda. Com o piloto, automatizamos a coleta "
              "e você recebe o resumo pronto toda sexta às 17h. Você pode aprovar "
              "o início na próxima semana, por favor? Se preferir, começo por uma "
              "única área e mostro o resultado antes de expandir. Obrigado pela atenção."),
}

CURRICULO_DEMO = {
    "tipo": "curriculo",
    "titulo": "Ana Ribeiro — Analista de Dados",
    "texto": ("Ana Ribeiro, analista de dados em São Paulo. Contato: "
              "ana.ribeiro@exemplo.com, (11) 98765-4321. Resumo: seis anos "
              "transformando dados operacionais em decisões, com foco em "
              "automação de relatórios e qualidade de dados. Experiência: "
              "na Vetor Logística, liderei a automação dos relatórios diários "
              "e reduzi o tempo de fechamento em 40%. Construí painéis usados "
              "por 120 gestores e treinei 25 colegas em SQL. Na Norte Varejo, "
              "implantei validações que cortaram erros de cadastro em 18% e "
              "entreguei previsões semanais para 300 lojas. Habilidades: SQL, "
              "Python, planilhas avançadas, visualização de dados e comunicação "
              "com áreas de negócio. Formação em Estatística e cursos de "
              "modelagem. Busco uma posição onde dados virem rotina, não exceção, "
              "com relatórios claros, prazos cumpridos e decisões registradas "
              "para toda a equipe acompanhar sem retrabalho."),
}


def demo():
    email = analisar(EMAIL_DEMO)
    curriculo = analisar(CURRICULO_DEMO)
    return {
        "agente": "ara162", "referencia": "2026-12-16",
        "simulacao_local": True,
        "email": {"titulo": email["titulo"], "nota": email["nota"],
                  "checklist": f"{email['checklist_cumpridos']}/{email['checklist_total']}",
                  "palavras": email["metricas"]["palavras"],
                  "legibilidade": email["metricas"]["legibilidade"]},
        "curriculo": {"titulo": curriculo["titulo"], "nota": curriculo["nota"],
                      "checklist": f"{curriculo['checklist_cumpridos']}/{curriculo['checklist_total']}",
                      "palavras": curriculo["metricas"]["palavras"],
                      "legibilidade": curriculo["metricas"]["legibilidade"]},
    }


def grafico_svg():
    d = demo()
    barras = [("E-mail — nota", d["email"]["nota"], "#38bdf8"),
              ("E-mail — legibilidade", d["email"]["legibilidade"], "#7dd3fc"),
              ("Currículo — nota", d["curriculo"]["nota"], "#2563eb"),
              ("Currículo — legibilidade", d["curriculo"]["legibilidade"], "#93c5fd")]
    linhas = []
    for i, (rotulo, valor, cor) in enumerate(barras):
        y = 92 + i * 62
        largura = round(520 * valor / 100)
        linhas.append(
            f'<text x="36" y="{y + 18}" fill="#dbeafe" font-size="16">{rotulo}</text>'
            f'<rect x="36" y="{y + 26}" width="520" height="18" rx="9" fill="#1e293b"/>'
            f'<rect x="36" y="{y + 26}" width="{largura}" height="18" rx="9" fill="{cor}"/>'
            f'<text x="{48 + largura}" y="{y + 41}" fill="#f0f9ff" font-size="16" '
            f'font-weight="bold">{valor}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="380" '
            'viewBox="0 0 720 380" font-family="DejaVu Sans, sans-serif">'
            '<rect width="720" height="380" rx="24" fill="#0b1220"/>'
            '<text x="36" y="48" fill="#f0f9ff" font-size="24" font-weight="bold">'
            'ARA 162 — Documentos Profissionais (demo)</text>'
            '<text x="36" y="72" fill="#94a3b8" font-size="14">'
            'Nota = checklist do tipo (70%) + legibilidade (30%) · 2026-12-16</text>'
            + "".join(linhas) + "</svg>\n")
