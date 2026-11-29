# Skills de Pesquisa Científica no Brasil

Conjunto de três *Agent Skills* modulares voltadas à elaboração, revisão e auditoria de trabalhos acadêmicos e científicos no Brasil (teses, dissertações, TCCs, projetos de pesquisa, artigos, relatórios técnico-científicos e protocolos éticos).

As skills seguem o padrão aberto de diretório `.agents/skills/<nome-da-skill>/SKILL.md` e utilizam carregamento progressivo (*progressive disclosure*): cada `SKILL.md` atua como roteador e aciona apenas os arquivos de `references/`, `templates/` e `scripts/` necessários para a tarefa.

## Skills incluídas

| Skill | Escopo | Fontes principais | Recursos |
| :--- | :--- | :--- | :--- |
| `abnt-normas-academicas` | Formatação, estrutura documental, citações, referências, numeração, sumários, resumos, artigos, projetos, relatórios e apresentação tabular | 15 normas vigentes da ABNT (incluindo NBR 10520:2023, NBR 6023:2025, NBR 14724:2024, NBR 15287:2025, NBR 10719:2025, NBR 6028:2021, NBR 6022:2018) + Normas de Apresentação Tabular do IBGE (3. ed., 1993) | `SKILL.md`, `references/` |
| `mrpr-redacao-escrita` | Revisão linguística, comunicacional e normativa (clareza, concisão, impessoalidade, ortografia/hífen, sintaxe, concordância, regência, pontuação e semântica) em 3 modos (científico/técnico, Padrão Ofício e atos normativos) | Manual de Redação da Presidência da República (MRPR, 3. ed., 2018) | `SKILL.md`, `references/`, `scripts/audit_texto_mrpr.py` |
| `etica-integridade-pesquisa` | Ética em pesquisa com seres humanos, proteção de dados pessoais, integridade científica e uso ético de Inteligência Artificial (5 camadas normativas + 2 módulos opcionais) | Lei nº 14.874/2024, Decreto nº 12.651/2025, Res. CNS nº 510/2016 e nº 738/2024, Guia INAEP / Matriz MARIAH v. 1.0, LGPD, LAI, ECA e ECA Digital (Lei nº 15.211/2025), Portaria CNPq nº 2.664/2026, FAPESP, ABC, UNESCO, COPE, SciELO, ALLEA, FAIR/CARE; módulos opcionais de Educação (ANPEd, MEC, CNE) e institucional (UFG / template adaptável) | `SKILL.md`, `references/` (8 módulos), `templates/` (4 modelos), `scripts/audit_etica_dados.py` |

## Estrutura do repositório

```text
.
├── .agents/
│   └── skills/
│       ├── abnt-normas-academicas/
│       │   ├── SKILL.md
│       │   └── references/
│       ├── etica-integridade-pesquisa/
│       │   ├── SKILL.md
│       │   ├── references/
│       │   ├── scripts/
│       │   └── templates/
│       └── mrpr-redacao-escrita/
│           ├── SKILL.md
│           ├── references/
│           └── scripts/
├── .gitignore
└── README.md
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/FernandoWCosta/skills-pesquisa-cientifica-brasil.git
cd skills-pesquisa-cientifica-brasil
```

### 1. Por projeto (recomendado para equipes e repositórios de tese/pesquisa)

Copie a pasta `.agents/skills/` para a raiz do seu projeto:

```bash
cp -r .agents/skills/ /caminho/do/seu/projeto/.agents/skills/
```

Ferramentas compatíveis com `.agents/skills/` (como Antigravity, Codex, Cursor e Gemini CLI) descobrem as skills automaticamente. Para o Claude Code, copie ou crie um link simbólico em `.claude/skills/`.

### 2. Global (disponível em todos os projetos da máquina)

```bash
mkdir -p ~/.agents/skills
cp -r .agents/skills/* ~/.agents/skills/
```

## Adaptação do módulo institucional (`etica-integridade-pesquisa`)

A skill `etica-integridade-pesquisa` contém dois módulos opcionais acionados sob demanda:

- `references/06_modulo_educacao_anped_mec_cne.md` — específico para pesquisas na área de Educação.
- `references/07_modulo_institucional_ufg_template.md` — traz o preenchimento de referência para a UFG e um bloco-template adaptável para qualquer IES ou CEP local (basta duplicar ou editar o arquivo substituindo os normativos internos da instituição).

## Scripts de auditoria (Python 3, biblioteca padrão)

Os scripts não exigem dependências externas (`pip install` desnecessário).

### Auditoria linguística (MRPR)

```bash
python3 .agents/skills/mrpr-redacao-escrita/scripts/audit_texto_mrpr.py arquivo.md
```

### Auditoria de ética, dados pessoais (LGPD) e declaração de IA

```bash
# Modo projeto de pesquisa (verifica CEP, LGPD, gestão de dados, declaração de IA)
python3 .agents/skills/etica-integridade-pesquisa/scripts/audit_etica_dados.py --modo projeto projeto.md

# Modo manuscrito (tese, dissertação, artigo)
python3 .agents/skills/etica-integridade-pesquisa/scripts/audit_etica_dados.py --modo manuscrito artigo.md

# Modo dados tabulares (CSV/TSV — detecta colunas e padrões de PII como CPF, e-mail, telefone)
python3 .agents/skills/etica-integridade-pesquisa/scripts/audit_etica_dados.py --modo dados amostra.csv
```

## Aviso sobre fontes normativas e direitos autorais

- Os arquivos em `references/` constituem fichas operacionais de consulta rápida elaboradas para orientar agentes de revisão e escrita científica. Em caso de dúvida ou conflito, prevalece o texto integral da fonte primária oficial.
- **Normas da ABNT:** as normas técnicas da ABNT são protegidas por direitos autorais. Os arquivos em `abnt-normas-academicas/references/` são resumos operacionais destinados ao apoio à escrita acadêmica, não substituem a consulta às normas oficiais adquiridas junto à ABNT e não devem ser redistribuídos como cópias das normas originais.
- Legislação federal brasileira (leis, decretos, resoluções, portarias), o MRPR, as Normas de Apresentação Tabular do IBGE e as recomendações da UNESCO, COPE, SciELO e ALLEA possuem fontes oficiais públicas citadas em cada módulo.
