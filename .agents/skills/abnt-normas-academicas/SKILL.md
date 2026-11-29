---
name: abnt-normas-academicas
description: >-
  Aplica, elabora e audita trabalhos acadêmicos e científicos (teses,
  dissertações, TCCs, projetos de pesquisa, artigos em periódicos, relatórios
  técnicos e/ou científicos, pôsteres, resumos, resenhas e recensões) segundo
  as 15 normas oficiais vigentes da ABNT e as Normas de Apresentação Tabular
  do IBGE (1993) presentes no corpus do projeto. Use esta skill sempre que
  precisar formatar, estruturar, redigir, citar, referenciar, ordenar,
  indexar, tabular ou revisar qualquer documento acadêmico ou científico em
  conformidade pura com a ABNT e o IBGE.
---

# Normas ABNT e IBGE para Trabalhos Acadêmicos e Científicos

Esta skill reúne o corpus integral (16 fontes oficiais — 15 normas ABNT vigentes + IBGE 1993), puro e auditado, sem contaminação por manuais universitários locais ou regras de projetos específicos.

---

## Regras Inegociáveis de Uso

1. **Fonte fechada e pureza normativa**: Aplique exclusivamente as normas prescritas nos arquivos de `references/` desta skill. Não invente regras não previstas pela ABNT/IBGE (ex.: família tipográfica obrigatória como Arial/Times, recuo de parágrafo textual em cm ou regras institucionais locais/manuais universitários).
2. **Prevalência de norma editorial externa**: Sem exigência editorial externa explícita, siga **100% fielmente** as prescrições ABNT/IBGE desta skill. Regras de periódico, edital, banca ou programa somente prevalecem quando o usuário ou veículo de submissão as informar explicitamente.
3. **Respeito rigoroso à modalidade normativa**: Preserve sempre a distinção exata registrada em cada regra:
   - `[OBRIGATÓRIO]`: imposição expressa (*deve*, *devem*, *elemento obrigatório*);
   - `[PROIBIDO]`: vedação expressa (*não pode*, *não devem*, *não se aplica*);
   - `[RECOMENDADO]`: orientação preferencial (*recomenda-se*, *convém*);
   - `[OPCIONAL / PERMITIDO]`: faculdade aberta ao autor (*pode*, *elemento opcional*);
   - `[DEFINIÇÃO]` / `[NOTA]` / `[EXEMPLO]` / `[ESCOPO]` / `[METADADO]`: nunca converta exemplo isolado em obrigação normativa.
4. **Fidelidade e prevalência texto vs. exemplo**: Os módulos preservam literalmente peculiaridades e lapsos gráficos presentes nos textos oficiais da ABNT e do IBGE. Havendo divergência entre regra textual expressa e exemplo impresso na própria norma, **aplique a regra textual expressa**.

---

## Protocolo Obrigatório em 3 Camadas

Antes de produzir, formatar ou auditar qualquer texto:

### Camada 1 — Identificação e Trava de Gênero Documental
1. Identifique explicitamente o gênero do documento (`Tese`, `Dissertação`, `TCC`, `Projeto de pesquisa`, `Artigo científico`, `Relatório técnico e/ou científico`, `Pôster técnico/científico` ou `Resumo/Resenha/Recensão`).
2. **Nunca misture requisitos de gêneros distintos** (ex.: não exigir folha de aprovação, resumo ou agradecimentos pré-textuais de tese em projeto de pesquisa; não posicionar agradecimentos no início de artigo científico; não exigir capa, sumário ou espaçamento 1,5 em pôster ou artigo; não exigir ficha catalográfica/lombada sem verificar a alternativa do formulário de identificação em relatório).
3. Consulte sempre a [Matriz Inter-Normas, Isolamento e Ressalvas](references/matriz_inter_normas_e_ressalvas.md) antes de cruzar normas.

### Camada 2 — Carregamento Exclusivo dos Módulos Pertinentes
Leia **integralmente** apenas os arquivos em `references/` exigidos pelo gênero e pelo elemento sob análise (todos possuem `< 400` linhas e `< 42` KB):

#### A. Módulos de Gênero Documental (6 gêneros ativos)
| Gênero | Norma e Edição Verificada na Capa | Arquivo de Referência |
| :--- | :--- | :--- |
| **Tese, Dissertação e TCC** | **ABNT NBR 14724:2024** (4ª ed., 16.12.2024; v. corrigida 01.04.2025 — Errata 1) | [Estrutura e apresentação de trabalhos acadêmicos](references/genero_01_tese_trabalho_academico_nbr_14724.md) |
| **Projeto de pesquisa** | **ABNT NBR 15287:2025** (3ª ed., 18.03.2025) | [Estrutura e apresentação de projeto de pesquisa](references/genero_02_projeto_pesquisa_nbr_15287.md) |
| **Artigo em periódico** | **ABNT NBR 6022:2018** (2ª ed., 16.05.2018) | [Estrutura e apresentação de artigo em publicação periódica](references/genero_03_artigo_periodico_nbr_6022.md) |
| **Relatório técnico e/ou científico** | **ABNT NBR 10719:2025** (5ª ed., 05.12.2025) | [Estrutura, apresentação e Formulário de identificação (Anexo A)](references/genero_04_relatorio_tecnico_cientifico_nbr_10719.md) |
| **Pôster técnico e científico** | **ABNT NBR 15437:2023** (2ª ed., 23.03.2023) | [Estrutura, dimensões e projeto gráfico de pôsteres](references/genero_05_poster_nbr_15437.md) |
| **Resumo, Resenha e Recensão** | **ABNT NBR 6028:2021** (2ª ed., 18.05.2021) | [Resumo (4.1), Resenha e Recensão (4.2)](references/transversal_03_resumo_resenha_recensao_nbr_6028.md) |

#### B. Módulos Transversais e Remissões Normativas de 2º Grau (Ativos)
| Tema / Elemento | Norma e Edição Vigente | Arquivo(s) de Referência |
| :--- | :--- | :--- |
| **Matriz inter-normas e isolamento** | Integração e fronteiras entre os 6 gêneros e as 11 normas transversais (20 módulos) | [Matriz Inter-Normas, Isolamento e Ressalvas](references/matriz_inter_normas_e_ressalvas.md) |
| **Numeração progressiva** | **ABNT NBR 6024:2012** (2ª ed., 01.02.2012; válida 01.03.2012) | [Seções, alíneas, subalíneas e indicativos](references/transversal_01_numeracao_progressiva_nbr_6024.md) |
| **Sumário** | **ABNT NBR 6027:2012** (2ª ed., 11.12.2012; válida 11.01.2013) | [Localização, estrutura e regras do sumário](references/transversal_02_sumario_nbr_6027.md) |
| **Resumo, resenha e recensão** | **ABNT NBR 6028:2021** (2ª ed., 18.05.2021) | [Regras gerais, resumo (4.1) e resenha/recensão (4.2)](references/transversal_03_resumo_resenha_recensao_nbr_6028.md) |
| **Lombada** | **ABNT NBR 12225:2023** (3ª ed., 28.04.2023) | [Apresentação da lombada e Figuras 1–6](references/transversal_04_lombada_nbr_12225.md) |
| **Índice** | **ABNT NBR 6034:2026** (3ª ed., 08.09.2026) | [Classificação, localização e elaboração de índices](references/transversal_05_indice_nbr_6034.md) |
| **Ordem alfabética** | **ABNT NBR 6033:2022** (2ª ed., 14.09.2022) | [Critérios de alfabetação e Anexo A](references/transversal_06_ordem_alfabetica_nbr_6033.md) |
| **Citações — Parte A (Gerais e chamadas)** | **ABNT NBR 10520:2023** (2ª ed., 19.07.2023) | [Regras gerais (1–5) e sistemas autor-data / numérico (6)](references/transversal_07a_citacoes_gerais_chamada_nbr_10520.md) |
| **Citações — Parte B (Tipos, notas e abreviaturas)** | **ABNT NBR 10520:2023** (2ª ed., 19.07.2023) | [Citação direta, indireta, *apud* (7), notas (8) e Anexo A](references/transversal_07b_citacoes_tipos_notas_anexo_nbr_10520.md) |
| **Referências — Parte A (Gerais, ordenação, Anexos A–B)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025 — c/ Emenda 1) | [Escopo, definições, regras gerais (1–6), ordenação (9) e Anexos A–B](references/transversal_08a_referencias_gerais_ordenacao_anexos_nbr_6023.md) |
| **Referências — Parte B1 (Modelos 7.1–7.6)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Monografias, teses, *e-books*, partes e correspondências](references/transversal_08b1_referencias_modelos_7_1_a_7_6_nbr_6023.md) |
| **Referências — Parte B2 (Modelos 7.7–7.10)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Periódicos, artigos, jornais, eventos e patentes](references/transversal_08b2_referencias_modelos_7_7_a_7_10_nbr_6023.md) |
| **Referências — Parte C1 (Modelos 7.11–7.14)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Documentos jurídicos, civis/cartórios, audiovisuais, sonoros e partituras](references/transversal_08c1_referencias_modelos_7_11_a_7_14_nbr_6023.md) |
| **Referências — Parte C2 (Modelos 7.15–7.20)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Iconográficos, cartográficos, tridimensionais e exclusivos *online*](references/transversal_08c2_referencias_modelos_7_15_a_7_20_nbr_6023.md) |
| **Referências — Parte D1 (Transcrição 8.1–8.4)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Autoria (física, jurídica, eventos, anônimos), título, edição e local](references/transversal_08d1_referencias_transcricao_elementos_nbr_6023.md) |
| **Referências — Parte D2 (Transcrição 8.5–8.13)** | **ABNT NBR 6023:2025** (3ª ed., 21.05.2025) | [Editora, data, descrição física, séries, notas, trabalhos acadêmicos e acesso](references/transversal_08d2_referencias_transcricao_elementos_nbr_6023.md) |
| **ISSN** | **ABNT NBR 10525:2025** (3ª ed., 23.10.2025) | [Estrutura, atribuição, apresentação e cálculo de dígito ISSN](references/transversal_09a_issn_nbr_10525.md) |
| **ISBN — Parte 1 (Seções 1–7)** | **ABNT NBR ISO 2108:2024** (2ª ed., 07.10.2024) | [Estrutura GTIN/ISBN, atribuição e exibição](references/transversal_09b1_isbn_nbr_iso_2108.md) |
| **ISBN — Parte 2 (Anexos A–E)** | **ABNT NBR ISO 2108:2024** (2ª ed., 07.10.2024) | [Princípios de atribuição, cálculo verificador, metadados ONIX e ISBN-A/URN](references/transversal_09b2_isbn_nbr_iso_2108.md) |
| **Tabelas — Parte A (Seções 1–4)** | **IBGE** (3ª ed., 1993) | [Conceitos, moldura, cabeçalho, sinais convencionais, fonte e notas](references/transversal_10a_tabelas_ibge_1993.md) |
| **Tabelas — Parte B (Seções 5–9, Anexos A–B)** | **IBGE** (3ª ed., 1993) | [Tempo, classes de frequência, arredondamento, diagramação e modelos](references/transversal_10b_tabelas_ibge_1993.md) |

### Camada 3 — Verificação e Auditoria Antes da Entrega Final
Ao revisar ou gerar qualquer trabalho acadêmico ou científico, confira obrigatoriamente **conforme o gênero ativo**:
1. **Estrutura e sequência do gênero**: elementos pré-textuais, textuais e pós-textuais (ou quadro único em pôster) na ordem exata da norma regente (`14724` sem capítulos; `15287` folha de rosto + sumário sem resumo; `6022` datas de submissão/aprovação + agradecimentos finais; `10719` alternativa ficha catalográfica vs. Formulário de identificação; `15437` título/autor/conteúdo obrigatórios e resumo opcional de até 100 palavras).
2. **Layout, margens, espaçamento e paginação do gênero**: regras aplicáveis ao gênero (`14724` e `15287`: A4, cor preta salvo ilustrações, `3 cm / 2 cm`, `1,5` vs. simples, contagem sem numeração nos pré-textuais e em `14724` exclusão do verso da folha de rosto; `6022` e `10719`: simples recomendado; `15437`: dimensões recomendadas e legibilidade obrigatória a 1 m).
3. **Consistência de sistema de citação**: jamais misturar autor-data com sistema numérico; não usar sistema numérico quando o documento empregar notas (`10520`, 6 e 6.2.2; `6023`, 9).
4. **Correspondência bidirecional**: toda citação deve corresponder a entrada na lista de referências ou nota (salvo entrevistas/discursos não publicados formalmente: `10520`, 5.3 e 7.1.7; e ressalvado `10719`, 4.2.3.1 sobre relatórios sem citações); toda referência da lista `Referências` deve ter sido citada.
5. **Tipografia, traços e pontuação**: destaque uniforme nas referências (`6023`, 6.7), caixa alta/baixa nas chamadas autor-data (`10520`, 6.1.1), pontuação de supressões (`[...]`), interpolações (`[...]`), alíneas/subalíneas (`6024`), **travessão** na identificação de apêndices, anexos, ilustrações e listas/títulos conforme o gênero (os textos normativos enunciam *travessão*; nos exemplos impressos das fontes, `14724` pp. 8–9 traz `—`, enquanto `14724` p. 12, `15287`, `6022` e `10719` trazem `–`), e sinais convencionais/moldura lateral aberta em tabelas (`IBGE, 1993`).
6. **Validação da própria skill**: ao atualizar módulos da skill, valide links, tamanhos (`< 780` linhas e `< 44` KB por arquivo) e ausência de vazamentos de normas externas.
