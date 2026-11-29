# Uso Ético de Inteligência Artificial na Pesquisa — INAEP e Matriz MARIAH (v. 1.0, 2026)

> **Fontes primárias:** INAEP/Ministério da Saúde — *Guia de Uso Ético de Inteligência Artificial em Pesquisa com Seres Humanos* (Versão 1.0, 2026, Voto nº 25/2026); INAEP — *MARIAH: Matriz de Avaliação de Risco em Inteligência Artificial em Pesquisa com Seres Humanos* (Versão 1.0, Brasília, 2026); Portaria CNPq nº 2.664/2026 (Art. 9º); Resolução CNS nº 738/2024.

---

## 1. Natureza do Instrumento e Relação com a Declaração Obrigatória

- `[DEFINIÇÃO]` **MARIAH (v. 1.0, 2026, pp. 3–4):** módulo operacional de apoio à identificação, classificação e documentação dos riscos relacionados ao uso de IA em pesquisas com seres humanos, aplicável a protocolos das Ciências da Saúde, **Ciências Humanas e Sociais** e pesquisas interdisciplinares.
- `[ESCOPO]` **Caráter de apoio (MARIAH, pp. 3–4, 49):** a MARIAH **não substitui** a análise ética colegiada nem aprova/reprova protocolos automaticamente; sua adoção é escolha institucional de cada CEP.
- `[OBRIGATÓRIO]` **Distinção entre declaração e acionamento da matriz (MARIAH, pp. 23–24, 43):**
  - **Declaração é sempre obrigatória** (Portaria CNPq nº 2.664/2026, Art. 9º, I, `c`): qualquer uso de IA generativa, inclusive rotineiro, deve ser declarado com ferramenta e finalidade;
  - **Acionamento da MARIAH** depende do **Passo 0 (Filtro de entrada)**: ocorre apenas quando a IA realiza **automação de decisão**, **geração de conteúdo** que integre o desenho da pesquisa, instrumentos de coleta, TCLE ou resultados, ou **intervenção** na condução do estudo.
  - **Uso rotineiro (declara, mas não aciona a matriz):** organização bibliográfica, transcrição de áudio, revisão gramatical, adequação de estilo ou tradução que não alterem o desenho nem produzam achados (*critério funcional:* removido o sistema, o conteúdo submetido seria substantivamente o mesmo — p. 43).

---

## 2. Percurso Operacional da MARIAH em 4 Passos

### Passo 0 — Filtros de Entrada (pp. 23–24, 37, 42–43)
1. **Filtro de IA:** o sistema realiza automação de decisão, geração de conteúdo integrante do estudo/TCLE/instrumentos/resultados ou intervenção no protocolo? (`Não` → uso rotineiro, fluxo ordinário com declaração; `Sim` → seguir ao Passo 1.)
2. **Filtro de Banco de Dados (Res. CNS nº 738/2024):** o protocolo usa banco de dados (próprio, de outra pesquisa ou de instituição externa)? (`Sim` → ativa **Eixo 3.b** na Versão A ou **Bloco 6.b** na Versão B.)

### Passo 1 — Caracterização do Contexto de Uso (8 Perguntas Obrigatórias, pp. 24–25, 37–38)
Não pontuam, mas são obrigatórias antes da avaliação:
1. Qual pergunta o sistema de IA foi desenvolvido para responder neste protocolo?
2. O sistema responde de forma autônoma ou subsidia decisão tomada por ser humano?
3. Qual o estado de identificação dos dados pessoais (identificáveis, pseudonimizados, anonimizados ou combinação por etapa)?
4. Qual o volume aproximado de registros de participantes?
5. Em que momento ocorre a anonimização em relação ao acesso pelos pesquisadores (se aplicável)?
6. Qual o papel do sistema (ferramenta de análise, objeto de desenvolvimento/treinamento ou ambos)?
7. Qual o destino previsto do modelo (restrito ao protocolo, uso futuro/amplo, compartilhamento ou não se aplica)?
8. Haverá compartilhamento do banco de dados com terceiros além das instituições participantes?

### Passo 2 — Duas Versões Compatíveis (pp. 6, 25–27, 33–40)
- **Versão A (Qualitativa — fluxograma sequencial em 5 eixos + 3.b):**
  - Eixo 1: Natureza e autonomia do sistema (influência do modelo, potencial de falha, oportunidade de contestação);
  - Eixo 2: Impacto sobre a pessoa participante (populações vulneráveis, inferência de atributos sensíveis, direito de exclusão do treinamento);
  - Eixo 3: Sensibilidade e governança dos dados (LGPD, transferência internacional, reidentificação por LLMs, consentimento para treinamento) + **Eixo 3.b** (Bancos de dados — Res. CNS nº 738/2024);
  - Eixo 4: Representatividade e transferibilidade (validação local, subgrupos, *data drift*);
  - Eixo 5: Supervisão humana e explicabilidade (*human-in-the-loop*, protocolo de falhas e retreinamento);
  - **Módulo Transversal Obrigatório (8 perguntas, p. 35):** identificação de versão, atualizações/retreinamento durante o estudo, avaliação de mudança de risco, monitoramento de desempenho, critérios de interrupção, desempenho diferencial por subgrupos, autoridade de supervisão em caso de discordância e rastreabilidade.
  - *Consolidação Versão A (p. 36):* nível final = **maior nível** identificado em qualquer eixo (pior cenário).
- **Versão B (Quantitativa — 7 blocos + 6.b, pp. 13–18, 37–40):**
  - Blocos: `1 Projeto` (22 pts), `2 Sistema` (17 pts), `3 Algoritmo` (14 pts), `4 Decisão` (8 pts), `5 Impacto` (62 pts), `6 Dados` (77 pts; Impacto + Dados = 50,5% do teto), `7 Mitigação` (bidirecional: até +75 risco, até −65 mitigações documentadas, até −23 evidências de transparência só-abate).
  - *Faixas sem banco de dados (teto 275):* Nível I `0–58`; Nível II `59–127`; Nível III `128–208`; Nível IV `209–275`.
  - *Faixas com Bloco 6.b ativado (+29 pts, teto 304 / avaliável 297):* Nível I `0–64`; Nível II `65–141`; Nível III `142–230`; Nível IV `231–304`.

### Passos 3 e 4 — Níveis I a IV e Requisitos Mínimos Cumulativos (pp. 27–29)

| Nível | Classificação | Perfil típico | Requisitos mínimos (cumulativos) |
| :---: | :--- | :--- | :--- |
| **I** | Baixo | Autonomia limitada; sem influência direta em decisões críticas ou desfechos; baixa sensibilidade; supervisão humana efetiva. | Declaração de uso de IA no protocolo e menção compreensível no TCLE/TALE. |
| **II** | Moderado | Papel relevante (ex.: apoio à codificação qualitativa com LLMs), consequências reversíveis, supervisão garantida. | `+` Descrição do sistema e origem dos dados de treinamento; conformidade LGPD e base legal. |
| **III** | Alto | Influência direta em decisões com potencial de dano, dados sensíveis em larga escala ou limitações de representatividade. | `+` Validação técnica; análise por subgrupos; comprovação de *human-in-the-loop*; Encarregado de Dados (DPO). |
| **IV** | Crítico | Alta autonomia, impacto direto potencialmente irreversível ou lacunas graves de supervisão/governança. | `+` Parecer técnico externo; plano de monitoramento contínuo com critérios de interrupção; notificação Anvisa (se SaMD); apreciação por CEP acreditado/habilitado em IA. |

---

## 3. Regra Crítica, Salvaguardas Automáticas e Segurança Operacional

- `[OBRIGATÓRIO]` **Regra crítica (MARIAH, pp. 12, 18–19, 30–31):** o nível de risco **não pode ser reduzido** por meras declarações de intenção após a classificação. Mitigações somente contam quando documentadas e verificáveis (e, na Versão B, exclusivamente dentro do Bloco 7).
- `[PROIBIDO]` **Dimensões não graduáveis e 4 salvaguardas automáticas (pp. 7, 19, 30–31, 45):**
  1. **Eliminatória de cadeia de custódia (3.b.2 / P6.b.2):** uso de banco externo sem Termo de Anuência Institucional (Res. CNS 738/2024, Art. 27, VI) bloqueia a análise de mérito e devolve o protocolo em diligência;
  2. **Diligência impeditiva de novo consentimento:** sistema adaptativo sem plano de novo consentimento devolve o protocolo como não avaliável;
  3. **Regra especial do Eixo 3.b:** salta o Nível II (1–2 respostas de risco → Nível III; 3+ → Nível IV);
  4. **Cláusula de Prevalência Ética (P4.1 / P4.2):** decisão sem revisão humana ou risco de dano irreversível ao participante faculta elevação imediata ao Nível IV independentemente da pontuação.
- `[PROIBIDO]` **Vazamento de dados via prompts:** nunca inserir dados pessoais identificáveis, entrevistas não anonimizadas, prontuários, manuscritos confidenciais ou projetos de terceiros em serviços abertos/gratuitos de IA sem garantia contratual/institucional de não retenção e não treinamento.
- `[OBRIGATÓRIO]` **Risco de reidentificação por LLMs (MARIAH, pp. 9–10, 16):** reconhecer que modelos de linguagem conseguem inferir identidades e atributos sensíveis a partir de textos aparentemente anonimizados; adotar revisão humana prévia antes de qualquer envio.
