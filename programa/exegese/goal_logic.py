"""D16: contradições necessárias de critérios estáticos já validados.
Não interpreta texto livre, não lê arquivos ou concede autoridade.
Cada critério descreve o mesmo objetivo conjunto; eventos temporais não são
expressáveis pelo contrato 1.0.0. Índices são 1-based, na ordem do contrato.
"""

LIMIT = 1048576


def goal_conflict(criteria):
    """Primeira contradição demonstrável (índice, índice), ou None.

    Aplicar somente após validar slots dos predicados estáticos. Não é um
    solucionador geral: ausência de contradição não prova satisfatibilidade.
    """
    paths = {}
    for index, criterion in enumerate(criteria, 1):
        pred, a = criterion["predicate_id"], criterion["arguments"]
        if pred not in {
            "files.stat.size_is", "files.stat.size_at_most", "files.sha256.equals",
            "files.text_count.at_least", "files.line_count.at_least",
            "files.word_count.at_least", "files.text_stats.at_least"
        }:
            continue
        # Limites necessários, não estimativas. Contagens não sobrepostas de
        # um literal UTF-8 consomem pelo menos len(literal em bytes) cada uma.
        state = paths.setdefault(a["path"], {"upper": LIMIT, "lower": 0,
                                             "hi_index": None, "lo_index": None,
                                             "digest": None})
        lower, upper = 0, LIMIT
        if pred == "files.stat.size_is":
            lower = upper = a["bytes"]
        elif pred == "files.stat.size_at_most":
            upper = a["max_bytes"]
        elif pred == "files.text_count.at_least":
            lower = a["min_count"] * len(a["needle"].encode("utf-8"))
        elif pred == "files.line_count.at_least":
            lower = a["min_lines"]
        elif pred == "files.word_count.at_least":
            lower = a["min_words"]
        elif pred == "files.text_stats.at_least":
            lower = max(a["min_lines"], a["min_words"])
        elif pred == "files.sha256.equals":
            previous = state["digest"]
            if previous is not None and previous[0] != a["sha256"]:
                return previous[1], index
            state["digest"] = (a["sha256"], index)
        if lower > state["lower"]:
            state["lower"], state["lo_index"] = lower, index
        if upper < state["upper"]:
            state["upper"], state["hi_index"] = upper, index
        if state["lower"] > state["upper"]:
            other = state["hi_index"] or state["lo_index"]
            return tuple(sorted((state["lo_index"], other)))
    return None
