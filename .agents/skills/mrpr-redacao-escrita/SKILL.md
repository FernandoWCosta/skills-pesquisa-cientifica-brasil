---
name: mrpr-redacao-escrita
description: Diretrizes operacionais e auditoria linguística, comunicacional e normativa baseadas exclusivamente no Manual de Redação da Presidência da República (MRPR, 3ª ed., 2018). Usar ao redigir, revisar ou auditar clareza, concisão, impessoalidade, ortografia/hífen, sintaxe (construção frasal, concordância, regência, pontuação, demonstrativos) e semântica (homônimos, parônimos, expressões evitáveis) em textos científicos/técnicos (Modo A), comunicações oficiais no Padrão Ofício (Modo B) ou atos normativos e processo legislativo (Modo C).
---

# MRPR — Redação, Escrita Oficial e Elaboração Normativa (3ª ed., 2018)

Esta skill codifica integralmente a **fonte fechada exclusiva** *Manual de Redação da Presidência da República* (MRPR), 3ª edição, revista, atualizada e ampliada (Brasília: Presidência da República, 2018, 189 p., ISBN 978-85-85142-96-4), mediante **carregamento progressivo** por modo operacional.

---

## Regras Inegociáveis e Fronteiras de Aplicação

1. **Fonte fechada exclusiva (MRPR, 3. ed., 2018):**
   - Toda prescrição normativa desta skill decorre exclusivamente do texto da 3ª edição (2018) do MRPR, referenciada no formato `(MRPR, 3. ed., seção, p. X)`.
   - `[PROIBIDO]` atribuir ao MRPR regras institucionais locais (ex.: manuais universitários/UFG) ou atos normativos supervenientes posteriores a 2018 não constantes da obra (como Decretos nº 9.758/2019, 10.139/2019 ou 12.002/2024).
2. **Regra de Ouro ante lapsos tipográficos da fonte:**
   - Exemplos impressos e lapsos tipográficos da edição de 2018 são preservados com fidelidade documental em notas explícitas. Em caso de conflito entre exemplo impresso e **regra textual expressa** do Manual (ou a norma padrão brasileira enunciada na própria seção), **prevalece sempre a regra textual expressa** (ver [matriz e ressalvas](references/00_matriz_modos_fronteiras_e_ressalvas.md)).
3. **Isolamento estrito entre Modos Operacionais (`A × B × C`):**
   - Classificar **sempre** o gênero textual antes de carregar regras e de executar auditoria; `[PROIBIDO]` importar regras formais de comunicações oficiais (Modo B) ou de atos normativos (Modo C) para o Modo A.
4. **Prevalência ABNT e proteção de fontes citadas no Modo A:**
   - Em documentos acadêmicos e científicos sob `abnt-normas-academicas`:
     - **ABNT prevalece** em chamadas autor-data no corpo do texto em caixa mista (ressalvadas siglas institucionais em `6.1.1.2` e chamadas abreviadas em notas de referência em `8.1.2` da `ABNT NBR 10520:2023`), posição do ponto após aspas/parênteses (`ABNT NBR 10520:2023`), bloco recuado de 4 cm, títulos de Referências (`ABNT NBR 6023:2025`), siglas entre parênteses `(SIGLA)` na primeira menção e layout do gênero;
     - `[PROIBIDO]` aplicar o subitem `10.6.1` (proibição de siglas de órgãos diretos e atos normativos) ou formatação do Padrão Ofício (Calibri/Carlito 12, margem 1,5 cm, fechos, numeração de parágrafos) ao Modo A;
     - `[PROIBIDO]` alterar **citações diretas de terceiros**, blockquotes, títulos de obras ou termos originais de fontes primárias sob pretexto de revisão estilística do MRPR.
5. **Vocabulário normativo fechado:** todas as fichas usam estritamente 9 etiquetas canônicas: `[OBRIGATÓRIO]`, `[PROIBIDO]`, `[RECOMENDADO]`, `[OPCIONAL / PERMITIDO]`, `[DEFINIÇÃO]`, `[NOTA]`, `[EXEMPLO]`, `[ESCOPO]` e `[METADADO]`.

---

## Protocolo de Acionamento Progressivo em 3 Camadas

1. **Camada 1 — Roteamento e Fronteiras (`sempre`):**
   - Identificar o modo (**Modo A**, **Modo B** ou **Modo C**) e consultar [00_matriz_modos_fronteiras_e_ressalvas.md](references/00_matriz_modos_fronteiras_e_ressalvas.md) sempre que houver dúvida de fronteira (`MRPR × ABNT`) ou conflito aparente em exemplo do Manual.
2. **Camada 2 — Varredura Determinística Inicial:**
   - Executar o script auxiliar [audit_texto_mrpr.py](scripts/audit_texto_mrpr.py) passando o modo exato (`--modo A`, `B` ou `C`). Por padrão, o script protege código, URLs, blockquotes (`>`), blocos recuados de citação no Modo A (`>= 4` espaços após linha em branco) e citações entre aspas duplas; no **Modo C**, trechos normativos entre aspas terminados em `(NR)` são inspecionados automaticamente pelo script (usar `--incluir-citacoes` apenas para revisar trechos citados de autoria própria).
3. **Camada 3 — Módulos Temáticos Sob Demanda:**
   - Ler apenas os arquivos de `references/` pertinentes à demanda e ao modo selecionado.

---

## Mapa Integral dos Módulos de Referência e Scripts

| Módulo / Artefato | Cobertura (MRPR, 3. ed., 2018) | Modos aplicáveis |
| :--- | :--- | :--- |
| [00_matriz_modos_fronteiras_e_ressalvas.md](references/00_matriz_modos_fronteiras_e_ressalvas.md) | Preliminares, Prefácio, Sinais (pp. 1–13), Matriz A×B×C, Fronteiras ABNT e Ressalvas | A, B, C |
| [01_atributos_redacao_e_estilo.md](references/01_atributos_redacao_e_estilo.md) | Cap. I (1–3.6, pp. 14–21): clareza, precisão, objetividade, concisão, coesão, coerência, impessoalidade, formalidade e padrão culto | A, B, C |
| [02a_comunicacoes_tratamento_vocativo_e_padrao_oficio.md](references/02a_comunicacoes_tratamento_vocativo_e_padrao_oficio.md) | Cap. II (4–5.2 + modelos pp. 22–36): tratamento, cargos, fechos e Padrão Ofício completo | **B** *(não importar layout para A)* |
| [02b_comunicacoes_tipos_em_mensagem_e_email.md](references/02b_comunicacoes_tipos_em_mensagem_e_email.md) | Cap. II (6–6.4.5, pp. 37–48): Ofício Circular/Conjunto, Exposição de Motivos, Sidof, Mensagem e E-mail | **B** *(contexto EM em C)* |
| [03_ortografia_hifen_e_microtipografia.md](references/03_ortografia_hifen_e_microtipografia.md) | Cap. III (7–10.6.1, pp. 49–59): ortografia/Volp, hífen (AO 2009), aspas, itálico, negrito, parênteses, travessão e siglas (`10.6.1` só C) | A, B, C *(10.6.1 exclusivo C)* |
| [04_sintaxe_construcao_frases_e_clareza.md](references/04_sintaxe_construcao_frases_e_clareza.md) | Cap. III (11–11.6, pp. 59–66): ordem direta, sujeito preposicionado, fragmentação, paralelismo, comparação e ambiguidade | A, B, C |
| [05_sintaxe_concordancia_e_regencia.md](references/05_sintaxe_concordancia_e_regencia.md) | Cap. III (11.7–11.8.1, pp. 66–78): concordância verbal (`a`–`m`), nominal e regência de 22 verbos frequentes | A, B, C |
| [06_sintaxe_pontuacao_e_demonstrativos.md](references/06_sintaxe_pontuacao_e_demonstrativos.md) | Cap. III (11.9–11.10.3, pp. 78–83): vírgula, ponto e vírgula, dois-pontos, interrogação, exclamação e demonstrativos | A, B, C |
| [07_semantica_homonimos_e_paronimos.md](references/07_semantica_homonimos_e_paronimos.md) | Cap. III (12–12.1, pp. 83–94): repetição, neologismos, estrangeirismos e 95 grupos de homônimos e parônimos | A, B, C |
| [08_semantica_expressoes_evitar_e_recomendaveis.md](references/08_semantica_expressoes_evitar_e_recomendaveis.md) | Cap. III (12.2, pp. 95–100): coloquialismos, cacófatos e 36 entradas lexicogramaticais normativas | A, B, C |
| [09_atos_normativos_fundamentos_e_checklist_d9191.md](references/09_atos_normativos_fundamentos_e_checklist_d9191.md) | Cap. IV (13–15.3, pp. 101–121): funções da lei, controle de constitucionalidade, reserva legal, proporcionalidade, remissões e 19 blocos do Anexo do Decreto nº 9.191/2017 | **C** *(apoio EM em B)* |
| [10a_tecnica_legislativa.md](references/10a_tecnica_legislativa.md) | Cap. V (16–18.2, pp. 122–134): sistemática interna/externa, artigos/parágrafos/incisos/alíneas/itens, agrupamentos, alteração `(NR)`/linha pontilhada, retificação/republicação e apostila | **C** |
| [10b_atos_normativos_e_especies.md](references/10b_atos_normativos_e_especies.md) | Cap. V (19–25.1, pp. 134–149): epígrafe, ementa, preâmbulo, objeto/âmbito, fecho, revogação, vigência, referenda e espécies normativas | **C** |
| [11_processo_legislativo.md](references/11_processo_legislativo.md) | Cap. VI (26–35.8, pp. 150–172): iniciativa, discussão, emendas, quóruns, sanção, veto, promulgação, publicação, seis ritos, MPs e consolidação | **C** *(apoio Mensagens em B)* |
| [audit_texto_mrpr.py](scripts/audit_texto_mrpr.py) | Script CLI determinístico em Python padrão (`--modo A\|B\|C`, `--json`, `--incluir-citacoes`, `--fail-on-findings`) | A, B, C |

---

## Protocolo de Auditoria Textual em 6 Passes

Ao revisar ou auditar um texto segundo esta skill, seguir a ordem abaixo preservando integralmente citações diretas alheias:

1. **Passe 1 — Enquadramento e Isolamento de Modo:** definir se o documento pertence ao **Modo A** (respeitando prevalência ABNT), **Modo B** (Ofício, Circular, Conjunto, EM, Mensagem ou E-mail) ou **Modo C** (ato normativo ou proposição legislativa) via [00_matriz_modos_fronteiras_e_ressalvas.md](references/00_matriz_modos_fronteiras_e_ressalvas.md).
2. **Passe 2 — Varredura Automática Determinística:** executar `python3 .agents/skills/mrpr-redacao-escrita/scripts/audit_texto_mrpr.py <arquivo> --modo <A|B|C>` para localizar infrações mecânicas de léxico, concordância impessoal, regência, hífen e forma oficial/legislativa (`--incluir-citacoes` apenas para revisar trechos citados de autoria própria; alterações `(NR)` no Modo C são verificadas automaticamente).
3. **Passe 3 — Clareza, Concisão e Sintaxe Oracional:** inspecionar ordem direta, sujeito preposicionado, frases fragmentadas, quebras de paralelismo, comparações elípticas e ambiguidades pronominais ([01](references/01_atributos_redacao_e_estilo.md), [04](references/04_sintaxe_construcao_frases_e_clareza.md)).
4. **Passe 4 — Concordância, Regência, Pontuação e Coesão Demonstrativa:** revisar impessoais/auxiliares, passiva com *se*, infinitivo, os 22 verbos de regência, pontuação e `este/esse/aquele` ([05](references/05_sintaxe_concordancia_e_regencia.md), [06](references/06_sintaxe_pontuacao_e_demonstrativos.md)).
5. **Passe 5 — Precisão Semântica, Homônimos/Parônimos e Tipografia:** verificar parônimos críticos, os 36 usos recomendáveis/evitáveis, hífen (AO 2009), aspas/itálico/travessão e siglas conforme o modo ([03](references/03_ortografia_hifen_e_microtipografia.md), [07](references/07_semantica_homonimos_e_paronimos.md), [08](references/08_semantica_expressoes_evitar_e_recomendaveis.md)).
6. **Passe 6 — Conformidade Específica (somente Modo B ou Modo C):**
   - **Modo B:** checar pronome de tratamento, concordância de 3ª pessoa, vocativo, fecho, numeração de parágrafos e estrutura de Ofício, EM, Mensagem ou E-mail ([02a](references/02a_comunicacoes_tratamento_vocativo_e_padrao_oficio.md), [02b](references/02b_comunicacoes_tipos_em_mensagem_e_email.md));
   - **Modo C:** validar checklist do Decreto nº 9.191/2017, remissões expressas, numeração `Art. 9º`/`10.`, linha pontilhada/`(NR)`, preâmbulo sem *considerandos*, revogação específica, vigência e fecho ([09](references/09_atos_normativos_fundamentos_e_checklist_d9191.md), [10a](references/10a_tecnica_legislativa.md), [10b](references/10b_atos_normativos_e_especies.md), [11](references/11_processo_legislativo.md)).
