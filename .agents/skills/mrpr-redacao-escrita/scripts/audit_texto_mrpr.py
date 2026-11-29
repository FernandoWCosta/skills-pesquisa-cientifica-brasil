#!/usr/bin/env python3
"""Auditor determinístico de texto conforme o Manual de Redação da Presidência da República (MRPR, 3. ed., 2018).

Uso:
    python3 audit_texto_mrpr.py <arquivo> [--modo A|B|C] [--json] [--incluir-citacoes] [--fail-on-findings]

Modos:
    A — Escrita transversal (científica, técnica, institucional): aplica somente regras transversais
        de gramática, sintaxe, ortografia/hífen e semântica do MRPR, respeitando fronteiras ABNT e
        protegendo citações diretas, blockquotes (> e blocos recuados de 4+ espaços após linha em branco),
        código e URLs.
    B — Comunicações oficiais (Cap. II): inclui Modo A + regras de tratamento, vocativos, fechos,
        Padrão Ofício, datas sem zero à esquerda e grafia de siglas (Cap. II e III).
    C — Atos normativos e técnica legislativa (Parte II): inclui Modo A + regras de numeração de
        artigos/parágrafos/alíneas/incisos, cláusulas de revogação/vigência, preâmbulo, fecho de
        portaria, siglas e proteção automática para revisão de dispositivos "(NR)" entre aspas.
"""

from __future__ import annotations

import argparse
import bisect
import dataclasses
import json
import re
import sys
from pathlib import Path
from typing import Callable


@dataclasses.dataclass(frozen=True)
class Finding:
    """Representa um achado determinístico de auditoria MRPR."""

    rule_id: str
    severity: str  # "ERRO" | "AVISO"
    modo_aplicacao: str  # "Transversal" | "Modo B" | "Modo C"
    line: int
    column: int
    match: str
    message: str
    suggestion: str
    mrpr_ref: str
    context: str


def _mask_region(buf: list[str], start: int, end: int) -> None:
    """Substitui caracteres não-quebra-de-linha por espaço, preservando linhas e colunas."""
    for idx in range(start, min(end, len(buf))):
        if buf[idx] != "\n":
            buf[idx] = " "


def _inside_spans(idx: int, spans: list[tuple[int, int]]) -> int | None:
    """Retorna o fim do span se idx estiver dentro de algum intervalo preservado, ou None."""
    for s_start, s_end in spans:
        if s_start <= idx < s_end:
            return s_end
    return None


def _mask_quotes_in_paragraph(
    buf: list[str],
    p_start: int,
    p_end: int,
    exempt_spans: list[tuple[int, int]] | None = None,
) -> None:
    """Mascara trechos entre aspas duplas (retas, curvas ou mistas) num parágrafo,
    ignorando símbolos de polegada (dígito + '"') ao abrir e preservando spans isentos `(NR)`.
    """
    spans = exempt_spans or []
    i = p_start
    while i < p_end:
        span_end = _inside_spans(i, spans)
        if span_end is not None:
            i = min(span_end, p_end)
            continue

        ch = buf[i]
        is_curly_open = ch == "“"
        is_straight_open = (
            ch == '"'
            and not (i > p_start and buf[i - 1].isalnum())
            and (i + 1 < p_end and not buf[i + 1].isspace())
        )
        if not (is_curly_open or is_straight_open):
            i += 1
            continue

        j = i + 1
        matched_end: int | None = None
        while j < p_end:
            inner_span_end = _inside_spans(j, spans)
            if inner_span_end is not None:
                j = min(inner_span_end, p_end)
                continue
            c = buf[j]
            if c == "”":
                matched_end = j + 1
                break
            if c == '"':
                next_is_word = j + 1 < p_end and buf[j + 1].isalnum()
                if not next_is_word:
                    matched_end = j + 1
                    break
            j += 1

        if matched_end is not None:
            _mask_region(buf, i, matched_end)
            i = matched_end
        else:
            i += 1


def _find_nr_spans(text: str) -> list[tuple[int, int]]:
    """Localiza blocos normativos de alteração/acréscimo encerrados por `(NR)`, mesmo com aspas internas."""
    spans: list[tuple[int, int]] = []
    min_search = 0
    for m_end in re.finditer(r'[”"][ \t]*\(NR\)', text):
        end_pos = m_end.end()
        window_start = max(min_search, m_end.start() - 8000)
        chunk = text[window_start : m_end.start()]

        # 1. Preferir abertura em início de linha com dispositivo normativo ou citação longa (Art., §, I, a), Parágrafo)
        line_opens = list(
            re.finditer(
                r'(?:^|\n)[ \t]*[“"](?=(?:Art\.|§|Parágrafo|[IVXLCDM]+\s*[–-]|[a-z]\)|[A-ZÁÉÍÓÚÂÊÔÃÕÇ]))',
                chunk,
            )
        )
        if line_opens:
            rel_start = line_opens[-1].start()
            if chunk[rel_start] == "\n":
                rel_start += 1
            spans.append((window_start + rel_start, end_pos))
            min_search = end_pos
            continue

        # 2. Caso contrário, buscar aspa de abertura inline no último bloco/linha
        last_nl = chunk.rfind("\n")
        inline_base = window_start + (last_nl + 1 if last_nl != -1 else 0)
        tail = text[inline_base : m_end.start()]
        inline_open = re.search(r'(?:^|(?<=[\s:(]))[“"]', tail)
        if inline_open:
            spans.append((inline_base + inline_open.start(), end_pos))
            min_search = end_pos

    return spans


def build_masked_text(text: str, incluir_citacoes: bool = False, modo: str = "A") -> str:
    """Gera cópia mascarada preservando exatamente o número de linhas e offsets de caractere.

    Sempre mascara: frontmatter YAML inicial, blocos de código cercados (``` ou ~~~),
    código inline (`...` ou ``...``) e URLs.
    Quando `incluir_citacoes=False`, também mascara:
      - blockquotes Markdown (`>`) em todos os modos;
      - blocos recuados de citação (`>= 4` espaços ou tab após linha em branco) no Modo A;
      - trechos entre aspas duplas (preservando dispositivos `(NR)` no Modo C).
    """
    buf = list(text)
    n = len(text)
    modo_norm = modo.upper()

    # 1. Frontmatter YAML no topo do arquivo
    if text.startswith("---\n") or text.startswith("---\r\n"):
        fm_match = re.match(r"\A---\r?\n.*?\r?\n---(?:\r?\n|\Z)", text, flags=re.DOTALL)
        if fm_match:
            _mask_region(buf, fm_match.start(), fm_match.end())

    # 2. Blocos de código cercados (``` ou ~~~), blockquotes (>) e blocos recuados no Modo A
    #    Itera sobre o buffer já mascarado no passo 1 para evitar falso trigger dentro do YAML.
    step1_text = "".join(buf)
    line_start = 0
    in_fence = False
    fence_char = ""
    fence_len = 0
    prev_was_blank_or_start = True
    in_indented_block = False

    for line in step1_text.splitlines(keepends=True):
        line_end = line_start + len(line)
        stripped = line.lstrip(" \t")
        if not in_fence:
            m_fence = re.match(r"^(`{3,}|~{3,})", stripped)
            if m_fence:
                in_fence = True
                fence_char = m_fence.group(1)[0]
                fence_len = len(m_fence.group(1))
                in_indented_block = False
                prev_was_blank_or_start = False
                _mask_region(buf, line_start, line_end)
            elif not incluir_citacoes and stripped.startswith(">"):
                in_indented_block = False
                prev_was_blank_or_start = False
                _mask_region(buf, line_start, line_end)
            elif line.strip() == "":
                in_indented_block = False
                prev_was_blank_or_start = True
            elif (
                not incluir_citacoes
                and modo_norm == "A"
                and (line.startswith("    ") or line.startswith("\t"))
                and not re.match(r"^[ \t]*(?:[-*+]|\d+[.)])\s+", line)
                and (prev_was_blank_or_start or in_indented_block)
            ):
                in_indented_block = True
                prev_was_blank_or_start = False
                _mask_region(buf, line_start, line_end)
            else:
                in_indented_block = False
                prev_was_blank_or_start = False
        else:
            _mask_region(buf, line_start, line_end)
            m_close = re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}[ \t]*\r?$", stripped)
            if m_close:
                in_fence = False
        line_start = line_end

    # 3. Código inline (`...` ou ``...``) em texto ainda não mascarado
    current = "".join(buf)
    for m in re.finditer(r"(?P<bt>`+)(?!`)[^\n]*?(?<!`)(?P=bt)", current):
        _mask_region(buf, m.start(), m.end())

    # 4. URLs e links Markdown URL
    current = "".join(buf)
    for m in re.finditer(r"https?://[^\s)>\]\"']+", current):
        _mask_region(buf, m.start(), m.end())

    # 5. Aspas duplas diretas por parágrafo (CRLF/LF), preservando dispositivos `(NR)` no Modo C
    if not incluir_citacoes:
        current = "".join(buf)
        nr_spans = _find_nr_spans(current) if modo_norm == "C" else []
        pos = 0
        for part in re.split(r"(\r?\n[ \t]*\r?\n)", current):
            part_end = pos + len(part)
            if not re.fullmatch(r"\r?\n[ \t]*\r?\n", part):
                _mask_quotes_in_paragraph(buf, pos, part_end, nr_spans)
            pos = part_end

    return "".join(buf[:n])


def _line_offsets(text: str) -> tuple[list[int], list[str]]:
    """Retorna lista de offsets iniciais de cada linha (0-based) e as linhas originais."""
    lines = text.splitlines()
    offsets: list[int] = []
    pos = 0
    for raw in text.splitlines(keepends=True):
        offsets.append(pos)
        pos += len(raw)
    if not offsets:
        offsets.append(0)
    return offsets, lines


def _offset_to_line_col(offsets: list[int], idx: int) -> tuple[int, int]:
    """Converte índice de caractere em (linha 1-based, coluna 1-based)."""
    line_idx = bisect.bisect_right(offsets, idx) - 1
    if line_idx < 0:
        line_idx = 0
    col = idx - offsets[line_idx] + 1
    return line_idx + 1, col


RuleFilter = Callable[[str, re.Match[str], int], bool]
# (rule_id, severity, modo_aplicacao, pattern, check_line_start, post_filter, msg_fn, suggestion, mrpr_ref)
RuleSpec = tuple[str, str, str, re.Pattern[str], bool, RuleFilter | None, Callable[[re.Match[str]], str], str, str]


def _const_msg(msg: str) -> Callable[[re.Match[str]], str]:
    return lambda _m: msg


_SEM_004_PREFIXES = {
    "trata",
    "tratam",
    "tratar",
    "trate",
    "trata-se",
    "depende",
    "dependem",
    "depender",
    "fala",
    "falam",
    "cuida",
    "cuidam",
    "precisa",
    "precisam",
    "tipos",
    "série",
    "conjunto",
    "análise",
    "estudo",
    "uso",
}


def _filter_sem_004(text: str, match: re.Match[str], _line_start_offset: int) -> bool:
    """Evita falsos positivos quando 'de formas/modos que' decorre de regência nominal/verbal anterior."""
    before = text[max(0, match.start() - 30) : match.start()].rstrip()
    m_prev = re.search(r"([A-Za-zÀ-ÿ-]+)$", before)
    if m_prev and m_prev.group(1).lower() in _SEM_004_PREFIXES:
        return False
    return True


def _filter_sin_003c(text: str, match: re.Match[str], _line_start_offset: int) -> bool:
    """Isenta comparações apositivas entre vírgulas ('Prefiro o A, mais simples do que o B, ao C')."""
    span = text[match.start() : match.end()]
    if re.search(r",\s*[^,]{0,40}\b(?:mais|menos|melhor|pior|maior|menor)\b[^,]{0,30}\bdo\s+que\b", span, re.IGNORECASE):
        return False
    return True


def _filter_fmt_001(text: str, match: re.Match[str], line_start_offset: int) -> bool:
    """Isenta variáveis algébricas minúsculas/maiúsculas ('x - y = 0') e equações com '=' imediato."""
    line_end = text.find("\n", match.end())
    if line_end == -1:
        line_end = len(text)
    window_left = text[max(line_start_offset, match.start() - 15) : match.start()]
    window_right = text[match.end() : min(line_end, match.end() + 25)]
    if re.search(r"(?:^|\s|\()[a-zA-Z]$", window_left) and re.match(r"^[a-zA-Z](?:$|\s|\)|=|,|\.)", window_right):
        return False
    if re.match(r"^[^.,;:\n]{1,25}=", window_right):
        return False
    return True


def _filter_com_005(text: str, match: re.Match[str], _line_start_offset: int) -> bool:
    """Isenta 'S.A.' e iniciais de prenomes seguidas de sobrenome capitalizado ('J.R. Silva')."""
    token = match.group(0)
    if token.upper() == "S.A.":
        return False
    # Apenas para iniciais com exatamente 2 letras pontuadas (ex.: J.R.)
    if re.fullmatch(r"(?:[A-Z]\.){2}", token):
        after = text[match.end() : match.end() + 25]
        if re.match(r"^\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]{2,}\b", after):
            return False
    return True


def _compile_rules(modo: str) -> list[RuleSpec]:
    """Compila as regras aplicáveis exclusivamente ao modo selecionado."""
    rules: list[RuleSpec] = []

    # --- REGRAS TRANSVERSAIS (Modos A, B, C) ---
    rules.extend([
        (
            "MRPR-SEM-001",
            "ERRO",
            "Transversal",
            re.compile(r"\b(?:à\s+medida\s+em\s+que|na\s+medida\s+que)\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Cruzamento locucional condenado pelo MRPR."),
            "Empregar 'à medida que' (proporção) ou 'na medida em que' (causa).",
            "MRPR, 3. ed., 12.2, p. 95",
        ),
        (
            "MRPR-SEM-002",
            "ERRO",
            "Transversal",
            re.compile(r"\bambos\s+(?:os|de|a)?\s*dois\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Pleonasmos com 'ambos' ('ambos os dois', 'ambos dois', etc.)."),
            "Usar apenas 'ambos' ou 'todos os dois' para enfatizar a dualidade.",
            "MRPR, 3. ed., 12.2, p. 96",
        ),
        (
            "MRPR-SEM-003A",
            "AVISO",
            "Transversal",
            re.compile(r"\ba\s+nível\s+(?:de|da|do|dos|das)\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Modismo 'a nível (de)' desaconselhado na redação formal."),
            "Substituir por 'em nível (de)' ou reformular ('no âmbito de', 'quanto a').",
            "MRPR, 3. ed., 12.2, p. 96",
        ),
        (
            "MRPR-SEM-003B",
            "AVISO",
            "Transversal",
            re.compile(
                r"\bao\s+nível\s+(?:de|da|do|dos|das)\b(?!\s+(?:mar|solo|chão|rio|lago|asfalto|piso|terreno|água)\b)",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("'Ao nível de' significa estritamente 'à mesma altura física de' (como 'ao nível do mar')."),
            "Se indicar instância ou relação temática, usar 'em nível (de)', 'com relação a' ou 'no que se refere a'.",
            "MRPR, 3. ed., 12.2, p. 96",
        ),
        (
            "MRPR-SEM-004",
            "ERRO",
            "Transversal",
            re.compile(r"\bde\s+(?:formas|maneiras|modos)\s+(?:que|a)\b", re.IGNORECASE),
            False,
            _filter_sem_004,
            _const_msg("Pluralização descabida de locução conectiva."),
            "Empregar sempre no singular: 'de forma que' / 'de modo que' / 'de forma a'.",
            "MRPR, 3. ed., 12.2, p. 97",
        ),
        (
            "MRPR-SEM-005",
            "AVISO",
            "Transversal",
            re.compile(r"\benquanto\s+que\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Construção coloquial 'enquanto que' desaconselhada."),
            "Usar 'enquanto', 'ao passo que' ou 'à medida que'.",
            "MRPR, 3. ed., 12.2, p. 97",
        ),
        (
            "MRPR-SEM-006",
            "AVISO",
            "Transversal",
            re.compile(
                r"(?:(?<!\bem\s)(?<!\bde\s)(?<!\bda\s)(?<!\bna\s)(?<!\bpela\s)(?<!\ba\s)(?<!\bsua\s)\bface\s+(?:a|ao|aos|à|às)\b|\bem\s+face\s+(?:a|ao|aos|à|às)\b)",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Locução 'face a' (ou 'em face à') preterida na redação oficial."),
            "Empregar 'em face de' (= diante de).",
            "MRPR, 3. ed., 12.2, p. 97",
        ),
        (
            "MRPR-SEM-007",
            "AVISO",
            "Transversal",
            re.compile(
                r"(?:\b(?:a\s+mesma|os\s+mesmos|as\s+mesmas)\s+(?:não|já|ainda|também|se|foi|foram|era|eram|será|serão|pode|podem|deve|devem|tem|têm|teve|tiveram|recusou|recusaram|aceitou|aceitaram|informou|informaram|solicitou|solicitaram|apresentou|apresentaram|encaminhou|encaminharam|assinou|assinaram|manifestou|manifestaram|negou|negaram|confirmou|confirmaram|atendeu|atenderam|decidiu|decidiram)\b"
                r"|\b(?:e|mas|pois|contudo|porém|entretanto|que)\s+o\s+mesmo\s+(?:não|ainda|também|foi|era|será|pode|deve|tem|teve|recusou|aceitou|informou|solicitou|apresentou|encaminhou|assinou|manifestou|negou|confirmou|atendeu|decidiu)\b"
                r"|(?:\bcom\s+[oa]s?|\b(?:d[oa]s?|n[oa]s?|pel[oa]s?|aos?|às))\s+mesm[oa]s?\s*(?:[,.;:!?]|(?=\s+(?:e|ou|para|em)\b)))",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Possível emprego de 'o(a) mesmo(a)' como substituto de pronome pessoal/anafórico."),
            "Eliminar a retomada, repetir o substantivo equivalente ou usar pronome pessoal/demonstrativo ('ele', 'dele', 'este').",
            "MRPR, 3. ed., 12.2, pp. 98–99",
        ),
        (
            "MRPR-SEM-008",
            "ERRO",
            "Transversal",
            re.compile(r"\b(?:e\s+nem|não\s+nem|nem\s+não|nem\s+tampouco)\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Redundância ou dupla negação com 'nem' ('nem' já significa 'e não' / 'e tampouco')."),
            "Empregar apenas 'nem' ou apenas 'tampouco'.",
            "MRPR, 3. ed., 12.2, p. 99",
        ),
        (
            "MRPR-SEM-009",
            "AVISO",
            "Transversal",
            re.compile(r"\bopinamento\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Termo 'opinamento' desaconselhado como sinônimo de parecer."),
            "Preferir 'opinião', 'parecer', 'entendimento' ou 'juízo'.",
            "MRPR, 3. ed., 12.2, p. 99",
        ),
        (
            "MRPR-SEM-010",
            "ERRO",
            "Transversal",
            re.compile(
                r"\b(?:ap(?:or|ôs|useram|onha|onham|ondo|osto|osta)\s+(?:o\s+)?veto|veto\s+(?:foi|é|será|seja|fosse)\s+aposto)\b",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Imprecisão vocabular: veto não se 'apõe'."),
            "Empregar 'opor veto' / 'oposto' (vetar é opor veto, não acrescentar).",
            "MRPR, 3. ed., 12.2, p. 99",
        ),
        (
            "MRPR-SEM-011",
            "ERRO",
            "Transversal",
            re.compile(r"\bno\s+que\s+pertine\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Forma verbal inexistente 'pertine' (derivação espúria)."),
            "Substituir por 'no que diz respeito', 'no que respeita', 'no tocante' ou 'com relação'.",
            "MRPR, 3. ed., 12.2, p. 100",
        ),
        (
            "MRPR-SEM-012",
            "ERRO",
            "Transversal",
            re.compile(
                r"\b(?:há|havia)\s+(?:\d+|um|uma|dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|vinte|trinta|cem|mil|muito|muitos|vários|poucos|alguns|cerca\s+de)\s+(?:anos?|meses|semanas?|dias?|horas?|minutos?|décadas?|séculos?|tempo)\s+atrás\b",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Pleonasmo temporal ('há/havia ... atrás')."),
            "Suprimir 'atrás' quando o verbo 'haver' já indicar tempo transcorrido.",
            "MRPR, 3. ed., 12.1, p. 85",
        ),
        (
            "MRPR-SEM-013",
            "ERRO",
            "Transversal",
            re.compile(r"\bao\s+em\s+vez\s+de\b", re.IGNORECASE),
            False,
            None,
            _const_msg("Cruzamento sintático inaceitável 'ao em vez de'."),
            "Escolher 'ao invés de' (ao contrário de) ou 'em vez de' (em lugar de).",
            "MRPR, 3. ed., 12.1, p. 87",
        ),
        (
            "MRPR-SIN-001",
            "ERRO",
            "Transversal",
            re.compile(
                r"(?:\b(?:houverem|houveram)\b(?!\s+(?:de\b|por\s+bem\b|[a-záéíóúâêôãõç]+(?:ado|ido|ído)\b|(?:posto|visto|feito|dito|escrito|aberto|coberto|impresso|eleito|morto|preso|suspenso|aceito|entregue)\b))|\b(?:podem|devem|vão|costumam|poderão|deverão|irão)\s+haver\b|\b(?:fazem|vão\s+fazer|podem\s+fazer|devem\s+fazer)\s+(?:\d+|dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|vinte|trinta|muitos|vários|alguns|poucos)\s+(?:anos?|meses|semanas?|dias?|horas?)\s*(?:que\b|desde\b|sem\b|em\b|hoje\b|agora\b|[,.;:!?]|$))",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Pessoalização indevida de verbo impessoal ('haver' existir / 'fazer' tempo) ou seu auxiliar."),
            "Manter o verbo impessoal e o respectivo auxiliar sempre na 3ª pessoa do singular ('houver', 'pode haver', 'faz cinco anos').",
            "MRPR, 3. ed., 11.7.1 a, pp. 67–68",
        ),
        (
            "MRPR-SIN-002",
            "ERRO",
            "Transversal",
            re.compile(
                r"\b(?:não\s+se\s+(?:assistem|precisam|tratam)|(?:assistem|precisam|tratam|assistiam|precisavam|tratavam|assistiram|precisaram|trataram)-se)\s+(?:a|à|ao|aos|às|de|da|do|das|dos)\b(?!\s*(?:igual\s+para\s+igual|perto|longe|muito|pouco|bem|mal)\b)",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Pluralização incorreta de verbo transitivo indireto com índice de indeterminação 'se'."),
            "Verbo transitivo indireto não é apassivável e permanece na 3ª pessoa do singular ('Assiste-se a...', 'Precisa-se de...', 'Trata-se de...').",
            "MRPR, 3. ed., 11.7.1 i, p. 70",
        ),
        (
            "MRPR-SIN-003A",
            "ERRO",
            "Transversal",
            re.compile(
                r"\bconsist(?:e|em|ia|iam|iu|iram|ir)\s+d[eao]s?\b(?!\s*(?:fato|modo|forma|maneira|certo|resto|novo)\b)",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Anglicismo de regência ('consistir de')."),
            "Usar 'consistir em'.",
            "MRPR, 3. ed., 11.8.1, p. 75",
        ),
        (
            "MRPR-SIN-003B",
            "ERRO",
            "Transversal",
            re.compile(
                r"\bped(?:e|em|i|ia|iam|imos|iu|ira|iram|irá|irão|iria|iriam|ir|indo|isse|issem|ido|ida)(?:-(?:me|te|lhe|lhes|nos|vos|se))?\b"
                r"(?:\s+(?:(?:aos?|às?)\s+[A-Za-zÀ-ÿ-]+(?:\s+(?:d[eao]s?\s+)?[A-Za-zÀ-ÿ-]+){0,2}"
                r"|a\s+(?:ele|eles|ela|elas|você|vocês|V\.\s*(?:Exa|Sa)\.|Vossa\s+\w+)))?\s+para\s+que\b",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Regência imprópria ('pedir para que')."),
            "Construir como 'pedir a alguém que faça algo'.",
            "MRPR, 3. ed., 11.8.1, p. 77",
        ),
        (
            "MRPR-SIN-003C",
            "ERRO",
            "Transversal",
            re.compile(
                r"\bpref(?:er(?:e|em|i|ia|iam|imos|iu|ira|iram|irá|irão|iria|iriam|ir|indo|isse|issem|ível)|ir(?:o|a|as|amos|am))\s+[^.!?\n]{1,50}\bdo\s+que\b",
                re.IGNORECASE,
            ),
            False,
            _filter_sin_003c,
            _const_msg("Regência incorreta com 'do que' após 'preferir'/'preferível'."),
            "Empregar a preposição 'a' ('preferir algo a outro'; 'preferível àquilo').",
            "MRPR, 3. ed., 11.8.1, p. 77",
        ),
        (
            "MRPR-SIN-003D",
            "AVISO",
            "Transversal",
            re.compile(
                r"\bimplic(?:a|am|ou|aram|ava|avam|ar|ando)\s+"
                r"(?:em\b(?!\s+(?:tese|parte|geral|princípio|regra|especial|particular|si|seguida|breve|suma)\b)"
                r"|na\b|no\b(?!\s+(?:mínimo|máximo|fundo|entanto|geral|final|início|caso)\b)|nas\b|nos\b)",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Regência 'implicar em' (sentido de acarretar) preterida em favor da sintaxe originária."),
            "Preferir construção transitiva direta ('implicar algo', 'implica a aceitação').",
            "MRPR, 3. ed., 11.8.1, p. 76",
        ),
        (
            "MRPR-SIN-004",
            "AVISO",
            "Transversal",
            re.compile(
                r"\b(?:(?:apesar|antes|além|depois)\s+d(?:o|a|os|as|este|esta|esse|essa)|mal\s+n(?:o|a|os|as))\s+"
                r"(?:(?!(?:para|sem|de|a|em)\b)[A-ZÁÉÍÓÚÂÊÔÃÕÇa-záéíóúâêôãõç]+\s+){1,4}"
                r"(?:ser|estar|ter|haver|proceder|informar|votar|cumprir|serem|estarem|terem|procederem|informarem|votarem|cumprirem)\b",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Possível contração de preposição com artigo/pronome de sujeito de oração infinitiva."),
            "Verificar se o substantivo é sujeito do infinitivo; se for, desdobrar a contração ('apesar de as relações estarem...', 'antes de estes requisitos...').",
            "MRPR, 3. ed., 11.2, pp. 61–62",
        ),
        (
            "MRPR-ORT-001",
            "ERRO",
            "Transversal",
            re.compile(
                r"\b(?:para-quedas?|para-quedistas?|manda-chuvas?|ponta-pés?|mal-criad[oa]s?|mal-vist[oa]s?|"
                r"co-obrigação|co-operar|co-operação|co-operador(?:a|es)?|co-operativ[oa]s?|co-ordenar|co-ordenador(?:a|es)?|co-ocupante|"
                r"des-human[oa]s?|in-hábil|in-human[oa]s?|anti-social|contra-regra|auto-estrada|infra-estrutura)\b",
                re.IGNORECASE,
            ),
            False,
            None,
            _const_msg("Emprego indevido de hífen conforme as regras do AO 2009 apresentadas no MRPR."),
            "Grafar aglutinado (ex.: 'paraquedas', 'malcriado', 'coobrigação', 'coordenar', 'desumano', 'antissocial', 'infraestrutura').",
            "MRPR, 3. ed., 9.1.1–9.1.2, pp. 51–53",
        ),
        (
            "MRPR-FMT-001",
            "AVISO",
            "Transversal",
            re.compile(r"(?<=[^\s|\d])[ \t]+-[ \t]+(?=[^\s|\d])"),
            False,
            _filter_fmt_001,
            _const_msg("Uso de hífen (-) entre espaços no lugar provável de travessão (–)."),
            "Usar travessão (–) em intercalações e antes de sigla (Modos B/C), nunca hífen (-).",
            "MRPR, 3. ed., 10.5, p. 57",
        ),
    ])

    # --- REGRAS EXCLUSIVAS MODO B (Comunicações Oficiais) ---
    if modo == "B":
        rules.extend([
            (
                "MRPR-COM-001A",
                "ERRO",
                "Modo B",
                re.compile(r"\b(?:Digníssim[oa]s?|Ilustríssim[oa]s?)\b|\b(?:DD|Ilm[oa]s?)\.(?!\w)", re.IGNORECASE),
                False,
                None,
                _const_msg("Forma de tratamento abolida ou dispensada nas comunicações oficiais."),
                "Suprimir 'Digníssimo (DD.)' e 'Ilustríssimo (Ilmo.)'; utilizar 'Senhor' ou o tratamento adequado ao cargo.",
                "MRPR, 3. ed., 4.1.2, p. 25",
            ),
            (
                "MRPR-COM-001B",
                "ERRO",
                "Modo B",
                re.compile(
                    r"^[ \t]*a\s+(?:Vossa\s+(?:Excelência|Senhoria)|Sua\s+Senhoria)\b",
                    re.IGNORECASE | re.MULTILINE,
                ),
                True,
                None,
                _const_msg("Fórmula de endereçamento proscrita ('A Vossa Excelência...', 'A Sua Senhoria...')."),
                "Empregar 'A Sua Excelência o Senhor' / 'Ao Senhor' no endereçamento e 'Excelentíssimo Senhor' no vocativo aos Chefes de Poder.",
                "MRPR, 3. ed., 4.1.2 e 5.1.4, pp. 24–25, 29",
            ),
            (
                "MRPR-COM-001B",
                "ERRO",
                "Modo B",
                re.compile(
                    r"\ba\s+(?:Vossa\s+(?:Excelência|Senhoria)|Sua\s+Senhoria)\s+[oa]\s+"
                    r"(?:Senhor(?:a)?|Ministr[oa]|Presidente|Secretári[oa]|Diretor(?:a)?|Chefe|"
                    r"Procurador(?:a)?|Ju[íi]z(?:a)?|Desembargador(?:a)?|Senador(?:a)?|Deputad[oa]|"
                    r"Embaixador(?:a)?|Governador(?:a)?|Prefeit[oa]|Reitor(?:a)?)\b",
                    re.IGNORECASE,
                ),
                False,
                lambda t, m, ls: bool(t[ls : m.start()].strip()),
                _const_msg("Fórmula de endereçamento proscrita ('a Vossa Excelência o Senhor...', 'a Sua Senhoria o Senhor...')."),
                "Empregar 'A Sua Excelência o Senhor' / 'Ao Senhor' no endereçamento (nunca com 'Vossa' ou 'Sua Senhoria').",
                "MRPR, 3. ed., 4.1.2 e 5.1.4, pp. 24–25, 29",
            ),
            (
                "MRPR-COM-002",
                "ERRO",
                "Modo B",
                re.compile(
                    r"\b(?:(?:Vossa|Sua)\s+(?:Excelência|Senhoria|Magnificência|Eminência|Santidade|Alteza|Majestade)|V\.\s*(?:Exa|Sa)\.)"
                    r"[^.!?\n]{0,60}"
                    r"\b(?:vos|vosso|vossa(?!\s+(?:Excelência|Senhoria|Magnificência|Eminência|Santidade|Alteza|Majestade)\b)|vossos|vossas|tendes|fazeis|sois|estais)\b",
                    re.IGNORECASE,
                ),
                False,
                None,
                _const_msg("Erro de concordância gramatical com pronome de tratamento."),
                "Pronomes de tratamento exigem verbo e possessivos/oblíquos na 3ª pessoa ('seu', 'sua', 'lhe', 'o/a', nunca 'vosso'/'vos').",
                "MRPR, 3. ed., 4.1.1, pp. 22–23",
            ),
            (
                "MRPR-COM-003",
                "ERRO",
                "Modo B",
                re.compile(
                    r"\b(?:[Rr]eiteramos|[Cc]om\s+os|[Aa]presentamos)\s+(?:nossos\s+)?protestos\s+de\s+(?:estima|consideração|apreço)\b|\b[Ss]em\s+mais\s+para\s+o\s+momento\b",
                ),
                False,
                None,
                _const_msg("Fecho obsoleto/condenado em comunicações oficiais do Poder Executivo."),
                "Adotar exclusivamente 'Respeitosamente,' (autoridades superiores) ou 'Atenciosamente,' (mesma hierarquia ou inferior).",
                "MRPR, 3. ed., 4.2, p. 26",
            ),
            (
                "MRPR-COM-004A",
                "ERRO",
                "Modo B",
                re.compile(
                    r"^[ \t]*(?:AVISO|MEMORANDO)\s+(?:(?:CONJUNTO\s+)?CIRCULAR\s+|CONJUNTO\s+)?N[º°o]\b",
                    re.IGNORECASE | re.MULTILINE,
                ),
                True,
                None,
                _const_msg("Epígrafe com 'Aviso' ou 'Memorando' abolida pela unificação do Padrão Ofício (3ª ed.)."),
                "Empregar a nomenclatura unificada 'OFÍCIO' (ou 'OFÍCIO CIRCULAR' / 'OFÍCIO CONJUNTO' / 'OFÍCIO CONJUNTO CIRCULAR').",
                "MRPR, 3. ed., 5.1 e 6.1, pp. 27, 37",
            ),
            (
                "MRPR-COM-004B",
                "AVISO",
                "Modo B",
                re.compile(r"^[ \t]*(?:Atenciosamente|Respeitosamente)[ \t]*$", re.MULTILINE),
                True,
                None,
                _const_msg("Fecho oficial sem vírgula final obrigatória."),
                "Pontuar obrigatoriamente com vírgula: 'Atenciosamente,' ou 'Respeitosamente,'.",
                "MRPR, 3. ed., 4.2, p. 26",
            ),
            (
                "MRPR-COM-004C",
                "AVISO",
                "Modo B",
                re.compile(r"^[ \t]*Prezad[oa]\s+Senhor(?:a)?\b", re.MULTILINE),
                True,
                None,
                _const_msg("Vocativo 'Prezado(a) Senhor(a)' fora do Padrão Ofício para autoridades."),
                "Usar 'Senhor [Cargo],' / 'Senhora [Cargo],' ou 'Excelentíssimo Senhor [Cargo],' (exceções: particulares sem cargo [4.4] ou e-mail [6.4.3.3]).",
                "MRPR, 3. ed., 4.1.2, 4.4, 5.1.5 e 6.4.3.3, pp. 24–26, 30, 47",
            ),
            (
                "MRPR-COM-006",
                "ERRO",
                "Modo B",
                re.compile(
                    r"\b(?:0[1-9][º°]?|1)\s+de\s+(?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b",
                    re.IGNORECASE,
                ),
                False,
                None,
                _const_msg("Grafia irregular do dia do mês em comunicação oficial (zero à esquerda ou '1' sem ordinal)."),
                "Grafar '1º de <mês>' no primeiro dia e cardinal sem zero à esquerda nos demais ('2 de fevereiro de 2018').",
                "MRPR, 3. ed., 5.1.3 c, p. 28",
            ),
        ])

    # --- REGRA DE SIGLAS COMUM A MODOS B E C ---
    if modo in {"B", "C"}:
        rules.append((
            "MRPR-COM-005",
            "ERRO",
            "Modos B/C",
            re.compile(r"(?<!\w)(?:[A-Z]\.){2,}|\b[A-Z]{2,}[’']s\b"),
            False,
            _filter_com_005,
            _const_msg("Sigla/acrônimo grafado com pontos intermediários/finais ou pluralizado com apóstrofo."),
            "Grafar siglas sem pontos ('ONU', 'CF', 'IBGE') e pluralizar sem apóstrofo com 's' minúsculo ('TREs') ou pelo artigo quando terminadas em S ('os DVS').",
            "MRPR, 3. ed., 10.6, pp. 58–59",
        ))

    # --- REGRAS EXCLUSIVAS MODO C (Atos Normativos e Técnica Legislativa) ---
    if modo == "C":
        rules.extend([
            (
                "MRPR-LEG-001A",
                "ERRO",
                "Modo C",
                re.compile(r"(?:\bArt\.?|§)\s*[1-9](?!\d)\s*\.(?=\s|[º°]|$)", re.IGNORECASE),
                False,
                None,
                _const_msg("Numeração cardinal com ponto antes do décimo dispositivo."),
                "Até o nono artigo ou parágrafo, adotar numeração ordinal sem ponto após o símbolo ('Art. 1º' .. 'Art. 9º'; '§ 1º' .. '§ 9º').",
                "MRPR, 3. ed., 16.2.1–16.2.2, pp. 124–126",
            ),
            (
                "MRPR-LEG-001B",
                "ERRO",
                "Modo C",
                re.compile(r"(?:\bArt\.?|§)\s*[1-9]\d+\s*[º°]", re.IGNORECASE),
                False,
                None,
                _const_msg("Numeração ordinal indevida a partir do dispositivo dez."),
                "A partir de 10, empregar numeração cardinal seguida de ponto-final ('Art. 10.', '§ 10.').",
                "MRPR, 3. ed., 16.2.1–16.2.2, pp. 124–126",
            ),
            (
                "MRPR-LEG-001C",
                "ERRO",
                "Modo C",
                re.compile(r"^[ \t]*[“\"]?(?:Art\.|§)\s*[1-9]\d+(?!\.|\d|\s*[º°])[ \t]+[A-ZÁÉÍÓÚÂÊÔÃÕÇ]", re.MULTILINE),
                True,
                None,
                _const_msg("Artigo ou parágrafo cardinal >= 10 sem ponto-final obrigatório após o número."),
                "Inserir ponto-final após o número cardinal ('Art. 10. O disposto...', '§ 10. Aplica-se...').",
                "MRPR, 3. ed., 16.2.1–16.2.2, pp. 124–126",
            ),
            (
                "MRPR-LEG-001D",
                "ERRO",
                "Modo C",
                re.compile(r"§\s*[úu]nico\b", re.IGNORECASE),
                False,
                None,
                _const_msg("Grafia proscrita '§ único'."),
                "Substituir por 'Parágrafo único.' (no início do dispositivo) ou 'parágrafo único' (citado no texto).",
                "MRPR, 3. ed., 16.2.2, p. 126",
            ),
            (
                "MRPR-LEG-002",
                "AVISO",
                "Modo C",
                re.compile(
                    r"^[ \t]*[a-z]\.[ \t]+[A-Za-zÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç]|^[ \t]*[IVXLCDM]+\s+-\s+",
                    re.MULTILINE,
                ),
                True,
                None,
                _const_msg("Formatação atípica de alínea ('a.') ou inciso com hífen curto ('I - ')."),
                "Grafar alíneas com parêntese ('a) ') e incisos com travessão/meia-risca ('I – ').",
                "MRPR, 3. ed., 16.2.3, pp. 126–127",
            ),
            (
                "MRPR-LEG-003",
                "ERRO",
                "Modo C",
                re.compile(r"\bRevogam-se\s+as\s+disposições\s+em\s+contrário\b", re.IGNORECASE),
                False,
                None,
                _const_msg("Cláusula de revogação genérica expressamente vedada desde a LC nº 95/1998."),
                "Listar expressamente cada ato normativo ou dispositivo revogado na cláusula de revogação específica.",
                "MRPR, 3. ed., 19.1.2.2, p. 138",
            ),
            (
                "MRPR-LEG-004",
                "ERRO",
                "Modo C",
                re.compile(r"^[ \t]*considerando\b", re.IGNORECASE | re.MULTILINE),
                True,
                None,
                _const_msg("Uso de 'CONSIDERANDO' em preâmbulo de ato normativo interno."),
                "Exceto em atos internacionais, não são admitidos considerandos; transferir justificativas para a Exposição de Motivos.",
                "MRPR, 3. ed., 19.1.1.4, p. 136",
            ),
            (
                "MRPR-LEG-005",
                "ERRO",
                "Modo C",
                re.compile(
                    r"(?:\b(?:artigos?|arts?\.|parágrafos?|incisos?|alíneas?|itens)|§§?)\s+"
                    r"(?:anterior(?:es)?|seguinte(?:s)?|supra|infra|retro)\b",
                    re.IGNORECASE,
                ),
                False,
                None,
                _const_msg("Remissão legislativa vaga ('anterior', 'seguinte' etc.)."),
                "Indicar expressamente o número/identificador exato do dispositivo objeto da remissão.",
                "MRPR, 3. ed., 14.2.6, p. 109",
            ),
            (
                "MRPR-LEG-006",
                "AVISO",
                "Modo C",
                re.compile(
                    r"(?:\b(?:entra\s+em\s+vigor|produz(?:irá)?\s+efeitos)[^.!?\n]{0,45}\b1[º°]?\s+de\s+janeiro\b"
                    r"|\bentra\s+em\s+vigor\s+(?:\d+|[a-zç]+)\s+(?:dias?|semanas?|meses|anos?)\s+após\s+a\s+data\s+de\s+sua\s+publicação\b)",
                    re.IGNORECASE,
                ),
                False,
                None,
                _const_msg("Cláusula de vigência em '1º de janeiro' ou segundo fórmula preterida ('X dias após a publicação')."),
                "Evitar 1º de janeiro (feriado/troca de governo) e preferir dia exato (decreto) ou 'no 1º dia do mês subsequente / do N-ésimo mês após a publicação' (lei).",
                "MRPR, 3. ed., 19.1.2.3, pp. 140–141",
            ),
            (
                "MRPR-LEG-008",
                "AVISO",
                "Modo C",
                re.compile(
                    r"\b(?:MEC|MJSP|MCTIC|MDH|MRE|MS|MF|MPDG|MAPA|MMA|MME|MTPA|MC|AGU|CGU|GSI|CC|PGFN|DOU|CF|LC|MP|EC|CPC|CPP|CLT|LDB|CTN|LINDB|LRF)\b"
                ),
                False,
                None,
                _const_msg("Sigla de órgão da administração direta, de ato normativo ou veículo oficial em texto normativo."),
                "Pelo art. 14, II, 'e' do Decreto nº 9.191/2017, é proibido usar siglas para órgãos da administração direta ou atos normativos no corpo da norma.",
                "MRPR, 3. ed., 10.6.1, p. 59",
            ),
            (
                "MRPR-LEG-009",
                "ERRO",
                "Modo C",
                re.compile(
                    r"\b(?:0[1-9][º°]?|1)\s+de\s+(?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b",
                    re.IGNORECASE,
                ),
                False,
                None,
                _const_msg("Data em ato normativo com zero à esquerda ou dia primeiro sem ordinal ('1 de <mês>')."),
                "Grafar dia sem zero à esquerda ('4 de março de 1998') e primeiro dia como '1º' ('1º de maio de 1998').",
                "MRPR, 3. ed., 16.2.3, p. 127",
            ),
        ])

    return rules


def _truncate_snippet(snippet: str, limit: int = 160) -> str:
    cleaned = snippet.strip()
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 3] + "..."


def audit_text(text: str, modo: str = "A", incluir_citacoes: bool = False) -> list[Finding]:
    """Executa todas as regras aplicáveis ao modo e retorna achados ordenados por posição."""
    modo_norm = modo.upper()
    if modo_norm not in {"A", "B", "C"}:
        raise ValueError(f"Modo inválido: {modo!r}. Use A, B ou C.")

    masked = build_masked_text(text, incluir_citacoes=incluir_citacoes, modo=modo_norm)
    offsets, orig_lines = _line_offsets(text)
    findings: list[Finding] = []

    for rule_id, severity, modo_app, pattern, check_line_start, post_filter, msg_fn, suggestion, mrpr_ref in _compile_rules(modo_norm):
        for match in pattern.finditer(masked):
            start = match.start()
            line, col = _offset_to_line_col(offsets, start)
            line_start_offset = offsets[line - 1]
            if check_line_start and text[line_start_offset:start].strip():
                continue
            if post_filter is not None and not post_filter(text, match, line_start_offset):
                continue
            raw_snippet = _truncate_snippet(text[match.start() : match.end()])
            line_text = orig_lines[line - 1].strip() if 0 <= line - 1 < len(orig_lines) else ""
            findings.append(
                Finding(
                    rule_id=rule_id,
                    severity=severity,
                    modo_aplicacao=modo_app,
                    line=line,
                    column=col,
                    match=raw_snippet,
                    message=msg_fn(match),
                    suggestion=suggestion,
                    mrpr_ref=mrpr_ref,
                    context=line_text[:180],
                )
            )

    # Checagem estrutural Modo C: MRPR-LEG-007 (Portaria com fecho histórico, suporte a '# PORTARIA', sem teto)
    if modo_norm == "C":
        first_non_empty = next((ln for ln in masked.splitlines() if ln.strip()), "")
        if re.match(r"^[ \t]*(?:#+[ \t]*)?PORTARIA\b", first_non_empty, re.IGNORECASE):
            for m_fecho in re.finditer(r"\bda\s+Independência\s+e\s+\d+[º°]\s+da\s+República\b", masked):
                line, col = _offset_to_line_col(offsets, m_fecho.start())
                line_text = orig_lines[line - 1].strip() if 0 <= line - 1 < len(orig_lines) else ""
                findings.append(
                    Finding(
                        rule_id="MRPR-LEG-007",
                        severity="ERRO",
                        modo_aplicacao="Modo C",
                        line=line,
                        column=col,
                        match=_truncate_snippet(text[m_fecho.start() : m_fecho.end()]),
                        message="Presença de fecho histórico da Independência/República em Portaria.",
                        suggestion="Remover o fecho; portarias não possuem fecho (apenas leis e decretos).",
                        mrpr_ref="MRPR, 3. ed., 25.1, p. 147",
                        context=line_text[:180],
                    )
                )

    findings.sort(key=lambda f: (f.line, f.column, f.rule_id))
    return findings


def _format_human(path: Path, modo: str, incluir_citacoes: bool, findings: list[Finding]) -> str:
    header = (
        f"Auditoria MRPR (3. ed., 2018) | Arquivo: {path} | Modo: {modo} | "
        f"Citações/Blockquotes: {'INCLUÍDOS' if incluir_citacoes else 'PROTEGIDOS (mascarados)'}"
    )
    if not findings:
        return f"{header}\nResultado: 0 achados determinísticos."

    erros = sum(1 for f in findings if f.severity == "ERRO")
    avisos = sum(1 for f in findings if f.severity == "AVISO")
    lines = [header, f"Total: {len(findings)} achados ({erros} ERRO, {avisos} AVISO)", "-" * 78]
    for f in findings:
        lines.append(
            f"[{f.severity}] {f.rule_id} ({f.mrpr_ref}) | L{f.line}:C{f.column} | '{f.match}'\n"
            f"  Motivo: {f.message}\n"
            f"  Sugestão: {f.suggestion}\n"
            f"  Trecho: {f.context}"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Auditor determinístico de texto conforme o MRPR (3ª ed., 2018)."
    )
    parser.add_argument("arquivo", type=Path, help="Caminho para o arquivo de texto (.md, .txt).")
    parser.add_argument(
        "--modo",
        choices=["A", "B", "C", "a", "b", "c"],
        default="A",
        help="Modo operacional: A (Transversal, padrão), B (Comunicação Oficial) ou C (Ato Normativo).",
    )
    parser.add_argument("--json", action="store_true", help="Emite saída estruturada em JSON.")
    parser.add_argument(
        "--incluir-citacoes",
        action="store_true",
        help="Inclui trechos entre aspas duplas e blockquotes (>) na varredura (desativado por padrão).",
    )
    parser.add_argument(
        "--fail-on-findings",
        action="store_true",
        help="Retorna código de saída 1 caso haja achados (padrão: 0 em auditoria consultiva).",
    )
    args = parser.parse_args(argv)

    if not args.arquivo.is_file():
        print(f"Erro: arquivo não encontrado: {args.arquivo}", file=sys.stderr)
        return 2

    text = args.arquivo.read_text(encoding="utf-8", errors="replace")
    modo = args.modo.upper()
    findings = audit_text(text, modo=modo, incluir_citacoes=args.incluir_citacoes)

    if args.json:
        payload = {
            "arquivo": str(args.arquivo),
            "modo": modo,
            "incluir_citacoes": args.incluir_citacoes,
            "total": len(findings),
            "erros": sum(1 for f in findings if f.severity == "ERRO"),
            "avisos": sum(1 for f in findings if f.severity == "AVISO"),
            "findings": [dataclasses.asdict(f) for f in findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(_format_human(args.arquivo, modo, args.incluir_citacoes, findings))

    if args.fail_on_findings and findings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
