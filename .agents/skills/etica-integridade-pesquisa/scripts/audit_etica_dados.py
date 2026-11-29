#!/usr/bin/env python3
"""
Auditoria determinística local para a skill `etica-integridade-pesquisa`.

Verifica, sem enviar dados a serviços externos (Python padrão):
1. Possível exposição de dados pessoais identificáveis (PII): CPF (com validação
   de dígito verificador), e-mails pessoais, telefones brasileiros e matrículas/RG
   explícitos — essencial antes de submeter textos/bases a periódicos ou IAs.
2. Expressões de risco ético em protocolos/manuscritos (ex.: alegação de "risco zero"
   ou "não há riscos" em pesquisas com participantes; atribuição de autoria à IA).
3. Verificação de presença de declarações obrigatórias conforme o modo:
   - `projeto`: checa menção a CEP/CAAE ou dispensa (CNS 510), LGPD/proteção de dados
     e declaração de uso/não uso de IA (CNPq 2.664/2026; MARIAH).
   - `manuscrito`: checa declaração de IA (CNPq/COPE/SciELO), conflito de interesses
     e procedimentos éticos/proveniência de dados.
   - `dados`: foco estrito em varredura de PII e colunas/campos identificadores em
     arquivos CSV/TXT/JSON/MD.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List


RE_CPF = re.compile(r"\b(\d{3}\.?\d{3}\.?\d{3}-?\d{2})\b")
RE_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
RE_PHONE_BR = re.compile(
    r"(?<!\d)(?:\+?55\s?)?(?:\(\d{2}\)|\b\d{2})\s?(?:9\d{4}|\d{4})[-\s]?\d{4}(?!\d)"
)
RE_RG_EXPLICITO = re.compile(r"\bRG\s*[:nº°.]*\s*\d[\d.\-]{4,12}\b", re.I)

RE_RISCO_ZERO = re.compile(
    r"\b(?:risco\s+zero|sem\s+riscos|n[aã]o\s+(?:h[aá]|oferece|apresenta|envolve)\s+riscos?)\b",
    re.I,
)
RE_AUTORIA_IA = re.compile(
    r"\b(?:coautor(?:a|ia)?\s+(?:de\s+|por\s+)?(?:IA|ChatGPT|LLM|intelig[êe]ncia\s+artificial)|"
    r"escrito\s+integralmente\s+por\s+(?:IA|ChatGPT|intelig[êe]ncia\s+artificial))\b",
    re.I,
)
RE_COLUNAS_PII = re.compile(
    r"\b(?:cpf|rg|nome_completo|data_nascimento|endereco|telefone|celular|prontuario|email)\b",
    re.I,
)

EMAIL_DOMINIOS_EXEMPLO = {"example.com", "exemplo.com", "dominio.com", "email.com"}


def validar_cpf(cpf_raw: str) -> bool:
    digits = re.sub(r"\D", "", cpf_raw)
    if len(digits) != 11 or digits == digits[0] * 11:
        return False
    nums = [int(c) for c in digits]
    s1 = sum(nums[i] * (10 - i) for i in range(9))
    d1 = (s1 * 10) % 11
    d1 = 0 if d1 == 10 else d1
    if nums[9] != d1:
        return False
    s2 = sum(nums[i] * (11 - i) for i in range(10))
    d2 = (s2 * 10) % 11
    d2 = 0 if d2 == 10 else d2
    return nums[10] == d2


def mascarar(valor: str) -> str:
    if len(valor) <= 6:
        return "***"
    return f"{valor[:3]}***{valor[-2:]}"


def auditar_texto(texto: str, modo: str) -> List[Dict[str, object]]:
    achados: List[Dict[str, object]] = []
    linhas = texto.splitlines()

    for idx, linha in enumerate(linhas, start=1):
        # 1. CPF válido
        for m in RE_CPF.finditer(linha):
            if validar_cpf(m.group(1)):
                achados.append(
                    {
                        "severidade": "ALTA",
                        "regra": "PII_CPF",
                        "linha": idx,
                        "mensagem": f"Possível CPF válido detectado ({mascarar(m.group(1))}). Remover/anonimizar antes de compartilhar ou enviar a serviços de IA (LGPD; Res. CNS 738/2024).",
                    }
                )

        # 2. E-mails (ignora domínios fictícios de exemplo)
        for m in RE_EMAIL.finditer(linha):
            email = m.group(0)
            dominio = email.split("@", 1)[1].lower()
            if dominio not in EMAIL_DOMINIOS_EXEMPLO:
                achados.append(
                    {
                        "severidade": "MEDIA",
                        "regra": "PII_EMAIL",
                        "linha": idx,
                        "mensagem": f"Endereço de e-mail detectado ({mascarar(email)}). Verificar se pertence a participante ou terceiro protegido (LGPD).",
                    }
                )

        # 3. Telefone brasileiro
        for m in RE_PHONE_BR.finditer(linha):
            achados.append(
                {
                    "severidade": "MEDIA",
                    "regra": "PII_TELEFONE",
                    "linha": idx,
                    "mensagem": f"Possível telefone brasileiro detectado ({mascarar(m.group(0))}). Verificar exposição de dado pessoal.",
                }
            )

        # 4. RG explícito
        for m in RE_RG_EXPLICITO.finditer(linha):
            achados.append(
                {
                    "severidade": "ALTA",
                    "regra": "PII_RG",
                    "linha": idx,
                    "mensagem": f"Possível número de RG detectado ({mascarar(m.group(0))}). Remover antes de divulgação ou envio a IA.",
                }
            )

        # 5. Checagens específicas para projeto/manuscrito
        if modo in ("projeto", "manuscrito"):
            if RE_RISCO_ZERO.search(linha):
                achados.append(
                    {
                        "severidade": "ALTA",
                        "regra": "ETICA_RISCO_ZERO",
                        "linha": idx,
                        "mensagem": "Expressão de 'risco zero' ou ausência total de riscos detectada. Em pesquisas com seres humanos, explicitar riscos reais e medidas de mitigação (Manual CONEP CHS; Res. CNS 510/2016).",
                    }
                )
            if RE_AUTORIA_IA.search(linha):
                achados.append(
                    {
                        "severidade": "ALTA",
                        "regra": "INTEGRIDADE_AUTORIA_IA",
                        "linha": idx,
                        "mensagem": "Possível atribuição de autoria ou redação integral à IA detectada. Vedada pela Portaria CNPq nº 2.664/2026 (Art. 9º, I, d), COPE e SciELO.",
                    }
                )

    # 6. Cabeçalho/campos identificadores em modo dados
    if modo == "dados" and linhas:
        for m in RE_COLUNAS_PII.finditer(linhas[0]):
            achados.append(
                {
                    "severidade": "MEDIA",
                    "regra": "DADOS_COLUNA_IDENTIFICADORA",
                    "linha": 1,
                    "mensagem": f"Coluna potencialmente identificadora no cabeçalho: '{m.group(0)}'. Conferir anonimização/pseudonimização (LGPD; Res. CNS 738/2024, Art. 8º).",
                }
            )

    # 7. Verificações documentais globais (ausência de declarações)
    if modo == "projeto":
        if not re.search(r"\b(?:CEP|CAAE|510/2016|14\.874/2024|dispensa\s+de\s+avalia[çc][ãa]o)\b", texto, re.I):
            achados.append(
                {
                    "severidade": "INFO",
                    "regra": "PROJETO_ENQUADRAMENTO_ETICO_AUSENTE",
                    "linha": 0,
                    "mensagem": "Não foi encontrada referência explícita a CEP/CAAE, Lei 14.874/2024, Res. CNS 510/2016 ou hipótese de dispensa.",
                }
            )
        if not re.search(r"\b(?:LGPD|13\.709/2018|prote[çc][ãa]o\s+de\s+dados|anonimiza[çc][ãa]o)\b", texto, re.I):
            achados.append(
                {
                    "severidade": "INFO",
                    "regra": "PROJETO_LGPD_AUSENTE",
                    "linha": 0,
                    "mensagem": "Não foi encontrada referência explícita à LGPD (Lei nº 13.709/2018) ou a medidas de proteção/anonimização de dados.",
                }
            )

    if modo in ("projeto", "manuscrito"):
        if not re.search(
            r"\b(?:intelig[êe]ncia\s+artificial|IAG|2\.664/2026|declara[çc][ãa]o\s+de\s+uso\s+de\s+IA)\b",
            texto,
            re.I,
        ):
            achados.append(
                {
                    "severidade": "INFO",
                    "regra": "DECLARACAO_IA_AUSENTE",
                    "linha": 0,
                    "mensagem": "Não foi identificada declaração de uso (ou não uso) de Inteligência Artificial Generativa (Portaria CNPq nº 2.664/2026, Art. 9º, I, c; COPE; SciELO).",
                }
            )

    return achados


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auditoria local de privacidade (PII), ética e declarações de integridade/IA."
    )
    parser.add_argument("arquivo", help="Caminho do arquivo de texto (.md, .txt, .csv, .json)")
    parser.add_argument(
        "--modo",
        choices=["projeto", "manuscrito", "dados"],
        default="manuscrito",
        help="Contexto de auditoria (padrão: manuscrito)",
    )
    parser.add_argument("--json", action="store_true", help="Emitir resultado em JSON")
    parser.add_argument(
        "--fail-on-findings",
        action="store_true",
        help="Retornar código de saída 1 se houver achados de severidade ALTA ou MEDIA",
    )
    args = parser.parse_args()

    caminho = Path(args.arquivo)
    if not caminho.is_file():
        print(f"Erro: arquivo não encontrado: {caminho}", file=sys.stderr)
        return 2

    texto = caminho.read_text(encoding="utf-8", errors="replace")
    achados = auditar_texto(texto, args.modo)

    if args.json:
        print(json.dumps({"arquivo": str(caminho), "modo": args.modo, "achados": achados}, ensure_ascii=False, indent=2))
    else:
        print(f"Auditoria [{args.modo}] — {caminho} ({len(achados)} achado(s))")
        for item in achados:
            loc = f"L{item['linha']}" if item["linha"] else "DOC"
            print(f"  [{item['severidade']:5}] {loc:>5} | {item['regra']} — {item['mensagem']}")

    if args.fail_on_findings and any(a["severidade"] in ("ALTA", "MEDIA") for a in achados):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
