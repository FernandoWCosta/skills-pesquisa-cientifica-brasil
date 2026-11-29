---
name: etica-integridade-pesquisa
description: >-
  Aplica, estrutura e audita ética em pesquisa com seres humanos, proteção de
  dados pessoais, integridade científica e uso ético de Inteligência Artificial
  em projetos, protocolos CEP, teses, dissertações, artigos e pareceres. Baseada
  no marco legal brasileiro vigente (Lei nº 14.874/2024, Decreto nº 12.651/2025,
  Res. CNS nº 510/2016 e nº 738/2024, Guia INAEP e Matriz MARIAH v. 1.0, LGPD,
  LAI, ECA e ECA Digital), normas de fomento (Portaria CNPq nº 2.664/2026,
  FAPESP, ABC, CAPES), padrões internacionais (UNESCO Ética da IA e Ciência Aberta,
  COPE, SciELO, ALLEA, FAIR, CARE) e módulos opcionais de Educação (ANPEd, MEC,
  CNE) e institucional (UFG / template adaptável). Use sempre que precisar avaliar
  necessidade de CEP, redigir seções éticas/LGPD, declarar uso de IA, auditar dados sensíveis ou
  verificar integridade científica.
---

# Ética, Proteção de Participantes, Integridade Científica e Uso de IA na Pesquisa

Esta skill codifica o ecossistema normativo de **ética em pesquisa com seres humanos, proteção de dados pessoais, integridade científica e uso responsável de IA**, organizado em **núcleo nacional/internacional** + **módulo setorial de Educação (opcional)** + **módulo institucional da UFG / template adaptável (opcional)**.

---

## Regras Inegociáveis de Uso

1. **Hierarquia normativa estrita:** aplique sempre `Lei federal > SNEP/INAEP/CNS > Agências de fomento > Política editorial do periódico > Normas institucionais locais > Guias internacionais/setoriais`. Consulte [00_matriz_hierarquia_e_vigencia.md](references/00_matriz_hierarquia_e_vigencia.md) em caso de dúvida.
2. **Isolamento de módulos opcionais:**
   - Carregue o módulo de **Educação** (`06_...`) apenas quando o projeto envolver Educação, escolas, docentes, estudantes ou políticas educacionais;
   - Carregue o módulo institucional **UFG** (`07_...`) apenas quando o pesquisador atuar na UFG (para usuários de outras instituições, trate-o estritamente como template adaptável).
3. **Respeito ao status de vigência e modalidade normativa:** preserve rigorosamente as etiquetas `[OBRIGATÓRIO]`, `[PROIBIDO]`, `[RECOMENDADO]`, `[OPCIONAL / PERMITIDO]`, `[DEFINIÇÃO]`, `[NOTA]`, `[ESCOPO]` e `[STATUS DE VIGÊNCIA]`. Nunca apresente parecer não homologado (ex.: Parecer CNE/CP 2026 sem publicação no DOU) ou guia orientador como lei vinculante.
4. **Sigilo e proteção de dados antes de usar IA:** `[PROIBIDO]` recomendar ou executar o envio de dados pessoais identificáveis, entrevistas não anonimizadas, prontuários, manuscritos confidenciais ou projetos submetidos a avaliação por pares em serviços externos de IA sem garantia contratual/institucional adequada.
5. **Proibição de fabricação:** nunca invente números de leis, artigos, CAAE, citações ou pareceres. Sinalize qualquer ponto que exija conferência jurídica ou deliberação do CEP local.

---

## Protocolo Obrigatório em 3 Camadas

### Camada 1 — Enquadramento e Travas
Antes de orientar, redigir ou auditar:
1. Identifique a atividade: **desenho de projeto / submissão ao CEP**, **gestão de bancos de dados / LGPD / LAI**, **redação de tese/dissertação/artigo**, **declaração de uso de IA** ou **revisão por pares / parecer científico**.
2. Verifique se há **participantes humanos**, **bancos de dados** (Res. CNS nº 738/2024), **crianças/adolescentes** (ECA / ECA Digital) ou **uso não rotineiro de IA** (Passo 0 da MARIAH).
3. Ative os módulos opcionais (`06` Educação e/ou `07` UFG) somente quando pertinentes ao contexto do usuário.

### Camada 2 — Carregamento Modular Sob Demanda e Varredura Automática
Leia apenas os módulos de `references/` necessários à demanda e, quando houver arquivo de texto/dados a inspecionar, execute o script auxiliar [audit_etica_dados.py](scripts/audit_etica_dados.py):

```bash
python3 .agents/skills/etica-integridade-pesquisa/scripts/audit_etica_dados.py <arquivo> --modo <projeto|manuscrito|dados>
```

| Módulo / Artefato | Cobertura Principal | Carregamento |
| :--- | :--- | :--- |
| [00_matriz_hierarquia_e_vigencia.md](references/00_matriz_hierarquia_e_vigencia.md) | Precedência normativa, fronteiras ABNT/MRPR e quadro de vigência | Sempre em dúvidas de hierarquia |
| [01_etica_participantes_lei14874_cns510_virtual.md](references/01_etica_participantes_lei14874_cns510_virtual.md) | Lei 14.874/2024, Decreto 12.651/2025, Res. CNS 510/2016, Ofício 17/2022, Res. CNS 738/2024 | Projetos com participantes ou bancos de dados |
| [02_protecao_dados_lgpd_lai_eca.md](references/02_protecao_dados_lgpd_lai_eca.md) | LGPD (13.709/2018), LAI (12.527/2011), ECA (8.069/1990) e ECA Digital (15.211/2025) | Dados pessoais, bases públicas ou menores |
| [03_integridade_cientifica_cnpq_capes_fapesp.md](references/03_integridade_cientifica_cnpq_capes_fapesp.md) | Portaria CNPq 2.664/2026 (DOU), IN 16/2026, FAPESP, ABC e CAPES | Fomento, Lattes, autoria, plágio e IA no Brasil |
| [04_uso_etico_ia_pesquisa_inaep_mariah.md](references/04_uso_etico_ia_pesquisa_inaep_mariah.md) | Guia INAEP v. 1.0 e Matriz MARIAH v. 1.0 (Passo 0, Versões A/B, Níveis I–IV, Regra Crítica) | Uso de IA em pesquisa com seres humanos / CEP |
| [05_publicacao_ciencia_aberta_unesco_cope_scielo_fair.md](references/05_publicacao_ciencia_aberta_unesco_cope_scielo_fair.md) | UNESCO (Ética da IA 2021, Ciência Aberta 2021, Guia IA 2023/2024), COPE (IA, *Peer Review*, Instituições), SciELO (2023), ALLEA, Singapura, FAIR, CARE, CRediT | Artigos, periódicos, pareceres e ciência aberta |
| [06_modulo_educacao_anped_mec_cne.md](references/06_modulo_educacao_anped_mec_cne.md) | ANPEd (Vols. 3–4), MEC (2026), CNE/CP (2026) e pesquisa escolar com menores | **Opcional** — pesquisas em Educação |
| [07_modulo_institucional_ufg_template.md](references/07_modulo_institucional_ufg_template.md) | Guia de Integridade UFG (2024), Declaração IA CEP/UFG (2026) e template para outras IES | **Opcional** — vínculos UFG ou adaptação local |

### Camada 3 — Auditoria Pré-Entrega e Modelos Operacionais
Utilize os templates prontos conforme a necessidade:
- [declaracao_uso_ia_cnpq_periodicos.md](templates/declaracao_uso_ia_cnpq_periodicos.md): modelos de declaração para teses, dissertações, projetos CNPq e artigos SciELO/COPE;
- [declaracao_ia_cep_pesquisa_humanos.md](templates/declaracao_ia_cep_pesquisa_humanos.md): rascunho de enquadramento de IA (Passo 0 + 8 perguntas da MARIAH + campos CEP/UFG);
- [secao_etica_dados_metodologia.md](templates/secao_etica_dados_metodologia.md): roteiro de redação da subseção de ética, proteção de dados e integridade na metodologia;
- [checklist_auditoria_etica_integridade.md](templates/checklist_auditoria_etica_integridade.md): verificação completa antes de submissão ao CEP, defesa ou envio a periódico.
