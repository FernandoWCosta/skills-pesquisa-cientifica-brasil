# ABNT NBR ISO 2108:2024 — Número Padrão Internacional de Livro (ISBN) — Parte 1: Escopo, Definições, Estrutura, Atribuição e Exibição (Seções 1–7)

> Este arquivo compõe, em conjunto com [transversal_09b2_isbn_nbr_iso_2108.md](transversal_09b2_isbn_nbr_iso_2108.md), a extração normativa integral da ABNT NBR ISO 2108:2024.

## 1. Identificação bibliográfica, Prefácio Nacional e Introdução

- **Norma:** ABNT NBR ISO 2108:2024 — *Informação e documentação — Número Padrão Internacional de Livro (ISBN)*. (ABNT NBR ISO 2108:2024, capa, p. i).
- **Edição e vigência:** Segunda edição, publicada em **07.10.2024**; **24 páginas** numeradas no corpo (além das páginas preliminares i–vii; página viii em branco com marca d'água); **ICS 01.140.20**. (ABNT NBR ISO 2108:2024, capa, p. i; Sumário, p. iii–iv).
- **Adoção internacional e elaboração:** Adoção idêntica, em conteúdo técnico, estrutura e redação, à **ISO 2108:2017**, elaborada pelo *Technical Committee Information and documentation* (ISO/TC 46), *Subcommittee Identification and description* (SC 9). No Brasil, elaborada pelo ABNT/CB-014 (Comitê Brasileiro de Informação e Documentação), Comissão de Estudo de Identificação e Descrição (CE-014:000.003); Projeto de Revisão em Consulta Nacional de `04.09.2024` a `03.10.2024`. (ABNT NBR ISO 2108:2024, Prefácio Nacional, p. v).
- **Substituição:** Esta Norma cancela e substitui a **ABNT NBR ISO 2108:2006**, a qual foi tecnicamente revisada. (ABNT NBR ISO 2108:2024, Prefácio Nacional, p. v).
- **Principais alterações em relação à edição anterior (2006):**
  - especificação das responsabilidades dos titulares que solicitam e atribuem o ISBN a publicações qualificadas;
  - exclusão das especificações relativas ao ISBN de dez dígitos e seu respectivo método de cálculo, pois desde janeiro de 2007 o ISBN só é válido no mercado editorial em sua forma de 13 dígitos;
  - inclusão de um novo Anexo informativo (Anexo E) sobre aplicação do ISBN em redes digitais (ISBN-A ou URN:ISBN);
  - especificações adicionais sobre metadados associados e atribuição do ISBN, particularmente para publicações digitais. (ABNT NBR ISO 2108:2024, Prefácio Nacional, p. v). *(Nota de fidelidade à fonte original: na p. v, a transição entre os períodos traz literalmente `"foram excluídos Um novo Anexo informativo"`, sem ponto final.)*
- **Introdução (p. vii):** Criado em 1970 como sistema internacional de identificação para a indústria de edição e comércio de livros, o ISBN acompanha a publicação monográfica desde a produção por todo o mercado editorial e de distribuição, apoiando sistemas de pedidos e inventário (editores, livreiros, bibliotecas e outras organizações), coleta de dados em novas e futuras edições, ampliação de pontos de venda, gestão de direitos e monitoramento de vendas. (ABNT NBR ISO 2108:2024, Introdução, p. vii).

---

## 2. Escopo e Referências normativas (Seções 1 e 2)

### 2.1 Escopo (Seção 1)
- `[DEFINIÇÃO]` / `[ESCOPO]` Este documento estabelece as especificações para o **Número Padrão Internacional de Livro (ISBN)** como um sistema de identificação internacional exclusivo para **cada formato ou edição de uma publicação monográfica** publicada ou produzida por uma editora ou produtor específico. Especifica a construção do ISBN, as regras para sua atribuição e uso, os metadados associados à alocação e a administração do sistema ISBN. (ABNT NBR ISO 2108:2024, seção 1, p. 1; *Scope*, p. v).
- `[OBRIGATÓRIO]` / `[PROIBIDO]` Este documento aplica-se a **publicações monográficas (livros)**, e **não a obras textuais (conteúdo)**. As publicações monográficas incluem seções ou capítulos individuais, quando apresentados separadamente, e certos tipos de produtos relacionados disponíveis ao público, independentemente de serem disponibilizados **para venda ou gratuitamente** (exemplos aplicáveis e não aplicáveis no Anexo A). (ABNT NBR ISO 2108:2024, seção 1, p. 1; *Scope*, p. vi).
- `[NOTA]` Orientações operacionais mais detalhadas constam na versão mais recente do Manual do Usuário, disponível na Autoridade de Registro para este documento (ver Seção 7). (ABNT NBR ISO 2108:2024, seção 1, Nota, p. 1).

### 2.2 Referências normativas (Seção 2)
- `[OBRIGATÓRIO]` Os documentos citados a seguir constituem requisitos quando referenciados no texto (para referências datadas, apenas as edições citadas; para não datadas — todas as listadas abaixo —, as edições mais recentes, incluindo emendas) (ABNT NBR ISO 2108:2024, seção 2, p. 1):
  - **ISO 639-2**, *Codes for the representation of names of languages – Part 2: Alpha-3 code*;
  - **ISO 3166-1**, *Codes for the representation of names of countries and their subdivisions – Part 1: Country code*;
  - **ISO 860-1**, *Date and time – Representations for information interchange – Part 1: Basic rules*; *(Nota de fidelidade à fonte original: na p. 1, a norma imprime literalmente `"ISO 860-1"` (omissão tipográfica do dígito `1` de ISO 8601-1); na Tabela D.1, p. 20, cita `"ISO 8601 (YYYYMMDD)"`.)*
  - **ISO/IEC 15420**, *Information technology – Automatic identification and data capture techniques – EAN/UPC bar code symbology specification*.
- `[NOTA]` **NOTA BRASILEIRA:** No Brasil, existe a **ABNT NBR 5892**, *Informação e documentação – Representação e formatos de tempo – Datas e horas – Apresentação*. (ABNT NBR ISO 2108:2024, seção 2, Nota Brasileira, p. 1).

---

## 3. Termos e definições (Seção 3)

Bases terminológicas mantidas por ISO e IEC: Plataforma de navegação ISO *Online* (`https://www.iso.org/obp`) e IEC *Electropedia* (`http://www.electropedia.org/`). Aplicam-se os seguintes termos e definições (ABNT NBR ISO 2108:2024, seção 3, p. 1–4):

- **3.1 dígito verificador** `[DEFINIÇÃO]`: caractere final na sequência *ISBN* (3.8), relacionado a todos os caracteres precedentes na sequência por um algoritmo matemático especificado e que pode ser usado para verificar a exatidão da sequência *ISBN* (3.8). (ABNT NBR ISO 2108:2024, seção 3.1, p. 2).
- **3.2 recurso contínuo** `[DEFINIÇÃO]`: publicação emitida ao longo do tempo, sem conclusão predeterminada e disponibilizada ao público em qualquer *suporte* (3.12), geralmente emitida em fascículos sucessivos ou integrados, que possui designações numéricas e/ou cronológicas. (ABNT NBR ISO 2108:2024, seção 3.2, p. 2).
  - `[NOTA]` / `[PROIBIDO]` *Nota 1 de entrada:* Os recursos contínuos incluem publicações seriadas como jornais, periódicos, revistas, *blogs*, entre outros, e recursos de integração contínua, como publicações de folhas soltas e *sites* que são continuamente atualizados. Os recursos contínuos **não se qualificam** para a cessão do ISBN. (ABNT NBR ISO 2108:2024, seção 3.2, Nota 1 de entrada, p. 2).
- **3.3 Digital Object Identifier / DOI®** `[DEFINIÇÃO]`: identificador permanente e acionável de uma entidade – física, digital ou abstrata – em redes digitais que fazem parte do sistema DOI. (ABNT NBR ISO 2108:2024, seção 3.3, p. 2).
  - `[NOTA]` *Nota 1 de entrada:* Ver ISO 26324. *Nota 2 de entrada:* Um nome DOI, quando compatível com a sintaxe DOI, é uma *string* que especifica um objeto único dentro do sistema DOI. (ABNT NBR ISO 2108:2024, seção 3.3, Notas 1–2 de entrada, p. 2).
- **3.4 Gestão de Direitos Digitais / DRM** `[DEFINIÇÃO]`: tecnologia baseada em *software* de criptografia usada para controlar o acesso ao conteúdo e distinta do *suporte* (3.12) de uma publicação digital específica. (ABNT NBR ISO 2108:2024, seção 3.4, p. 2).
  - `[NOTA]` *Nota 1 de entrada:* Diferentes configurações podem ser aplicadas dentro do *software* DRM para impor restrições de uso ou ativar recursos adicionais específicos. (p. 2).
  - `[NOTA]` *Nota 2 de entrada:* Uma única edição de uma publicação pode ser disponibilizada por meio de diferentes fornecedores que aplicam diferentes *softwares* DRM e/ou diferentes restrições de uso. (p. 2).
  - `[NOTA]` *Nota 3 de entrada:* O DRM "social" denota um tipo específico de DRM no qual as credenciais sobre o cliente são registradas no produto usando a tecnologia de marca d'água, mas que não impõe quaisquer restrições de uso. A menos que o DRM "social" seja explicitamente declarado, as referências ao DRM neste documento significam a tecnologia DRM baseada em *software* de criptografia. (ABNT NBR ISO 2108:2024, seção 3.4, Notas 1–3 de entrada, p. 2).
- **3.5 edição** `[DEFINIÇÃO]`: manifestações de uma publicação incorporando essencialmente o mesmo conteúdo. (ABNT NBR ISO 2108:2024, seção 3.5, p. 2).
  - `[NOTA]` *Nota 1 de entrada:* Uma única edição de uma publicação pode ser publicada em vários suportes. (p. 2).
  - `[NOTA]` **NOTA BRASILEIRA:** Todos os exemplares produzidos a partir de um original ou matriz. (ABNT NBR ISO 2108:2024, seção 3.5, Nota 1 de entrada e Nota Brasileira, p. 2).
- **3.6 código GTIN (*Global Trading Item Number*)** `[DEFINIÇÃO]`: sequência única de três dígitos emitidos pelo GS1 *Global Office* e alocados exclusivamente à Autoridade de Registro da ABNT NBR ISO 2108. (ABNT NBR ISO 2108:2024, seção 3.6, p. 3).
- **3.7 titular** `[DEFINIÇÃO]`: nome comercial ou marca sob o(a) qual um trabalho é publicado. (ABNT NBR ISO 2108:2024, seção 3.7, p. 3). *(Nota de fidelidade à fonte original: na tradução oficial brasileira da norma, o termo correspondente a "imprint" (selo editorial) foi vertido como `titular`; as Notas 1 e 2 de entrada usam "selos editoriais" e "marcas").*
  - `[NOTA]` *Nota 1 de entrada:* Uma editora pode ter vários selos editoriais para direcionar seus livros para mercados específicos. *Nota 2 de entrada:* Em alguns casos, múltiplos selos editoriais podem ser resultado de fusões ou aquisições de diferentes empresas que desejam diferenciar suas marcas. *Nota 3 de entrada:* Uma marca é um nome e não apenas um logotipo. (ABNT NBR ISO 2108:2024, seção 3.7, Notas 1–3 de entrada, p. 3).
- **3.8 Número Padrão Internacional de Livro / ISBN** `[DEFINIÇÃO]`: identificador para *publicações monográficas* (3.10) alocado sob a égide da Autoridade de Registro a um *prefixo editorial* (3.16), de acordo com as especificações da ABNT NBR ISO 2108. (ABNT NBR ISO 2108:2024, seção 3.8, p. 3).
- **3.9 ISBN-A** `[DEFINIÇÃO]`: serviço que permite que um *ISBN* (3.8) seja expresso no sistema DOI, incluindo-o na sequência de sintaxe de um *DOI* (3.3). (ABNT NBR ISO 2108:2024, seção 3.9, p. 3).
  - `[NOTA]` *Nota 1 de entrada:* O ISBN-A permite que um ISBN específico se torne acessível ou clicável na *web*. (ABNT NBR ISO 2108:2024, seção 3.9, Nota 1 de entrada, p. 3).
- **3.10 publicação monográfica** `[DEFINIÇÃO]`: publicação concebida como um todo em uma parte ou destinada a ser concluída dentro de um número finito de peças por sua *editora* (3.15) e disponibilizada ao público em qualquer *suporte* (3.12). (ABNT NBR ISO 2108:2024, seção 3.10, p. 3).
- **3.11 publicação impressa sob demanda** `[DEFINIÇÃO]`: publicação impressa em resposta a um pedido do cliente em vez de ser fornecida a partir de um estoque existente detido pelo distribuidor ou *editora* (3.15). (ABNT NBR ISO 2108:2024, seção 3.11, p. 3).
- **3.12 suporte** `[DEFINIÇÃO]`: propriedades físicas ou digitais básicas de uma publicação que a diferenciam como um produto. (ABNT NBR ISO 2108:2024, seção 3.12, p. 3).
  - `[EXEMPLO]` A mesma edição de uma publicação pode aparecer em diferentes suportes, incluindo os seguintes: capa dura; brochura; livro de áudio de CD; *braille*; *e-book online*. (ABNT NBR ISO 2108:2024, seção 3.12, Exemplo, p. 3).
- **3.13 detalhes-suporte** `[DEFINIÇÃO]`: esclarecimento ou detalhe adicional que descreve mais o *suporte* (3.12) de uma publicação específica. (ABNT NBR ISO 2108:2024, seção 3.13, p. 3).
  - `[EXEMPLO]` Podem ser necessários detalhes adicionais para descrever suportes específicos de uma publicação da mesma edição, por exemplo, capa dura e sobrecapa, brochura, PDF ou EPUB. (ABNT NBR ISO 2108:2024, seção 3.13, Exemplo, p. 3).
- **3.14 característica do suporte** `[DEFINIÇÃO]`: características físicas ou técnicas de uma publicação particular que fornecem mais informações sobre seu uso particular e acesso. (ABNT NBR ISO 2108:2024, seção 3.14, p. 4).
  - `[EXEMPLO]` Outras informações podem ser necessárias sobre as características específicas dos suportes da mesma edição de uma publicação, a fim de descrevê-las adequadamente, por exemplo, cor da capa, fonte do texto e tamanho ou região de DVD. (ABNT NBR ISO 2108:2024, seção 3.14, Exemplo, p. 4).
- **3.15 editora** `[DEFINIÇÃO]`: pessoa física ou jurídica responsável por todas as etapas da criação, produção, distribuição e comercialização de publicações digitais ou impressas. (ABNT NBR ISO 2108:2024, seção 3.15, p. 4).
  - `[NOTA]` *Nota 1 de entrada:* A editora é normalmente responsável pelo conteúdo e por qualquer risco financeiro envolvido no processo. *Nota 2 de entrada:* Os autores podem ser seus próprios editores, assumindo as próprias funções acima; isso é conhecido como edição do autor. (ABNT NBR ISO 2108:2024, seção 3.15, Notas 1–2 de entrada, p. 4).
- **3.16 prefixo editorial** `[DEFINIÇÃO]`: pessoa física ou jurídica que tenha solicitado e recebido um *ISBN* (3.8) válido e genuíno, alocado sob a égide da Autoridade de Registro, e de acordo com as regras especificadas pela Autoridade de Registro, para identificar uma *publicação monográfica* (3.10). (ABNT NBR ISO 2108:2024, seção 3.16, p. 4). *(Nota de fidelidade à fonte original: em 3.16 (p. 4), o termo `prefixo editorial` é definido como o solicitante/titular do ISBN (equivalente a "registrant" no texto ISO), enquanto na seção 4.4 (p. 6) designa o terceiro elemento numérico do código ISBN.)*
  - `[NOTA]` *Nota 1 de entrada:* O titular geralmente é a editora da publicação, mas, excepcionalmente, pode ser um intermediário agindo em nome ou no lugar da editora. (ABNT NBR ISO 2108:2024, seção 3.16, Nota 1 de entrada, p. 4).
- **3.17 grupo registrante** `[DEFINIÇÃO]`: área de atuação determinada pela Autoridade de Registro da ABNT NBR ISO 2108 que pode ser baseada em país, idioma ou região. (ABNT NBR ISO 2108:2024, seção 3.17, p. 4).
- **3.18 mercado editorial** `[DEFINIÇÃO]`: rede de produtores, distribuidores e varejistas que fornecem bens e serviços para os consumidores. (ABNT NBR ISO 2108:2024, seção 3.18, p. 4).
- **3.19 restrição de uso** `[DEFINIÇÃO]`: limite em que um usuário pode acessar uma determinada *publicação monográfica* (3.10) digital. (ABNT NBR ISO 2108:2024, seção 3.19, p. 4).
  - `[NOTA]` *Nota 1 de entrada:* As restrições de uso para uma publicação digital geralmente são determinadas pelo *software* DRM. *Nota 2 de entrada:* Se o mesmo conteúdo estiver disponível separadamente com diferentes conjuntos de restrições de uso, cada um desses conjuntos constituirá uma publicação monográfica separada. (ABNT NBR ISO 2108:2024, seção 3.19, Notas 1–2 de entrada, p. 4).
  - `[EXEMPLO]` As restrições de uso determinadas para uma publicação controlam se é possível permitir que o texto seja falado, determinar a porcentagem de impressão das páginas e/ou se o livro pode ser emprestado a outro consumidor. (ABNT NBR ISO 2108:2024, seção 3.19, Exemplo, p. 4).

---

## 4. Construção do Número Padrão Internacional de Livro (Seção 4)

### 4.1 Estrutura geral de um ISBN (Seção 4.1)
- `[OBRIGATÓRIO]` Um ISBN deve ser alocado de acordo com as especificações do Anexo A, deve conter **13 dígitos**, ser composto apenas por **numerais arábicos de `0` a `9`**, e ser formado pelos cinco elementos a seguir (ABNT NBR ISO 2108:2024, seção 4.1, alíneas a–e, p. 5):
  - a) **código GTIN**;
  - b) **grupo registrante**;
  - c) **prefixo editorial**;
  - d) **publicação**;
  - e) **dígito verificador**.
- `[NOTA]` Em edições anteriores (em vigor antes de 1º de janeiro de 2007), especificava-se um ISBN de dez dígitos (0 a 9, admitindo a letra `X` apenas no dígito verificador). Os ISBN agora são válidos **apenas na forma de 13 dígitos** (não se utilizam mais os prefixos transitórios `ISBN-10` ou `ISBN-13`). (ABNT NBR ISO 2108:2024, seção 4.1, notas de rodapé 1 e 2, p. 5).
- `[OBRIGATÓRIO]` Quando exibido em forma de **leitura humana** (em contraste com a forma usada por equipamentos de processamento de dados), o ISBN **deve ser precedido exclusivamente pelas letras `ISBN`**. (ABNT NBR ISO 2108:2024, seção 4.1 e nota de rodapé 2, p. 5).
- `[RECOMENDADO]` É indicado que cada um dos elementos do ISBN seja separado dos outros por um **hífen**. (ABNT NBR ISO 2108:2024, seção 4.1, p. 5).
- `[EXEMPLO]` `ISBN 978-90-70002-34-3` (ABNT NBR ISO 2108:2024, seção 4.1, Exemplo, p. 5).
- `[OPCIONAL / PERMITIDO]` Em países onde o alfabeto latino não é usado, a abreviação apropriada para "Número Padrão Internacional de Livro" na escrita local pode ser fornecida em conjunto com as letras `ISBN` exigidas no alfabeto latino. (ABNT NBR ISO 2108:2024, seção 4.1, p. 5).

### 4.2 Código GTIN (Seção 4.2)
- `[OBRIGATÓRIO]` O primeiro elemento de um ISBN deve ser um **prefixo GTIN de três dígitos**. As informações técnicas que especificam os prefixos GTIN válidos atribuídos ao ISBN devem estar disponíveis na Autoridade de Registro (ver Anexo B). (ABNT NBR ISO 2108:2024, seção 4.2, p. 5).

### 4.3 Elemento do grupo registrante (Seção 4.3)
- `[OBRIGATÓRIO]` O segundo elemento de um ISBN deve indicar o **grupo registrante**, identificando um agrupamento nacional, geográfico, linguístico específico ou outro agrupamento ao qual o ISBN pertence, sendo alocado pela Autoridade de Registro. (ABNT NBR ISO 2108:2024, seção 4.3, p. 5).
- `[OBRIGATÓRIO]` O elemento grupo registrante varia de acordo com a produção de publicação dentro do grupo. Sua extensão (duração) é determinada pela Autoridade de Registro, cujas regras de validação do tamanho de grupo registrante devem estar disponíveis na própria Autoridade de Registro. (ABNT NBR ISO 2108:2024, seção 4.3, p. 5).

### 4.4 Prefixo editorial (Seção 4.4)
- `[OBRIGATÓRIO]` O terceiro elemento de um ISBN deve indicar o **titular** para esse ISBN, alocado a partir das faixas atribuídas a cada prefixo editorial segundo regras da Autoridade de Registro (na maioria dos casos, refere-se a uma editora). (ABNT NBR ISO 2108:2024, seção 4.4, p. 6).
- `[OPCIONAL / PERMITIDO]` Em determinadas circunstâncias (como fusões ou atividades comerciais envolvendo publicações particulares), mais de um editor pode compartilhar um elemento registrante; além disso, dentro de cada prefixo editorial ou faixa específica de grupo registrante, um bloco comum de elementos cadastrais pode ser reservado para atribuir ISBN individuais aos editores. (ABNT NBR ISO 2108:2024, seção 4.4, p. 6).
- `[OPCIONAL / PERMITIDO]` / `[PROIBIDO]` Excepcionalmente, um prefixo editorial pode ser atribuído a um intermediário agindo em nome de uma editora ou que não foi capaz de obter um ISBN da editora. A um intermediário comissionado pela editora **apenas para cumprir a documentação do ISBN não pode ser atribuído** um prefixo editorial em seu próprio direito. (ABNT NBR ISO 2108:2024, seção 4.4, p. 6).
- `[OBRIGATÓRIO]` O elemento registrante varia conforme a produção projetada de cada editor; sua duração deve ser determinada pelas especificações do sistema ISBN e diretrizes da Autoridade de Registro, onde devem estar disponíveis as regras de validação do comprimento do prefixo editorial dentro de determinado grupo registrante. (ABNT NBR ISO 2108:2024, seção 4.4, p. 6).

### 4.5 Elemento de publicação (Seção 4.5)
- `[OBRIGATÓRIO]` O quarto elemento de um ISBN deve ser o **elemento de publicação**, alocado de acordo com o Anexo A. Geralmente é atribuído à publicação pela editora da publicação monográfica; em alguns casos, pode ser alocado de um bloco de elementos cadastrais comum reservado para esse fim. Sua duração é determinada pela duração do grupo registrante e pelos elementos cadastrais precedentes. (ABNT NBR ISO 2108:2024, seção 4.5, p. 6).

### 4.6 Dígito verificador (Seção 4.6)
- `[OBRIGATÓRIO]` O quinto e último elemento de um ISBN é o **dígito verificador**, calculado usando um **algoritmo de módulo 10** (detalhes normativos no Anexo C). (ABNT NBR ISO 2108:2024, seção 4.6, p. 6).

---

## 5. Atribuição de um ISBN (Seção 5)

- `[OBRIGATÓRIO]` / `[OPCIONAL / PERMITIDO]` Um prefixo editorial deve ser alocado mediante solicitação do titular de uma publicação monográfica qualificada das faixas atribuídas pela Autoridade de Registro. Titulares que somente pretendem produzir uma publicação podem receber um ISBN de um bloco de elementos cadastrais comum reservado para esse objetivo dentro das faixas desse prefixo editorial. (ABNT NBR ISO 2108:2024, seção 5.1, p. 6).
- `[OBRIGATÓRIO]` Como parte do pedido de um ISBN ou de um elemento registrante do ISBN, o titular deve fornecer detalhes básicos de contato administrativo conforme especificação e orientação da Autoridade de Registro, para conclusão do registro nos registros de atribuição. (ABNT NBR ISO 2108:2024, seção 5.2, p. 6).
- `[OBRIGATÓRIO]` Como parte da solicitação de um ISBN ou prefixo editorial, e **cada vez que um ISBN for atribuído**, o titular deve fornecer metadados específicos da publicação conforme especificação e orientação da Autoridade de Registro (ver Anexo D). (ABNT NBR ISO 2108:2024, seção 5.3, p. 6).
- `[PROIBIDO]` Uma vez que um ISBN é atribuído a uma publicação, esse ISBN **não pode** ser alterado, substituído ou reutilizado. (ABNT NBR ISO 2108:2024, seção 5.4, p. 7).
- `[RECOMENDADO]` / `[OPCIONAL / PERMITIDO]` / `[OBRIGATÓRIO]` Quando editoras usam intermediários para gerar produtos com diferentes detalhes de suporte, ou suportes com diferentes características ou restrições de uso de *e-books*, convém que forneçam ISBN separados para cada produto separadamente. Caso não o façam, o intermediário pode atribuir seus próprios ISBN exclusivamente se os produtos forem disponibilizados no mercado editorial (recebendo os elementos cadastrais para este fim). Nesse caso, os ISBN e metadados relacionados devem ser reportados de volta à editora (*"a editora"* no texto original) e a outras agências bibliográficas, juntamente com o ISBN original da editora (se existir), que também deve ser incluído para permitir agregação de dados de venda do mesmo título. (ABNT NBR ISO 2108:2024, seção 5.5, p. 7).

---

## 6. Localização, exibição e administração (Seções 6 e 7)

### 6.1 Localização e exibição em publicações (Seção 6)
- `[OBRIGATÓRIO]` **Geral:** O ISBN deve sempre aparecer na publicação. (ABNT NBR ISO 2108:2024, seção 6.1, p. 7).
- `[OBRIGATÓRIO]` **Publicações impressas — posição no texto:** O ISBN deve ser impresso no **verso da página de rosto** da publicação ou, se isso não for possível, no **pé da própria página de rosto** ou **em conjunto com o registro de direitos autorais**. (ABNT NBR ISO 2108:2024, seção 6.2.1, p. 7).
  - `[NOTA]` **NOTA BRASILEIRA:** No Brasil, o ISBN faz parte dos **Dados Internacionais de Catalogação na Publicação**. (ABNT NBR ISO 2108:2024, seção 6.2.1, Nota Brasileira, p. 7).
- `[OBRIGATÓRIO]` / `[RECOMENDADO]` **Publicações impressas — código de barras:** O ISBN deve ser representado em forma legível por máquina (código de barras) usando a simbologia **EAN/UPC**, de acordo com a **ISO/IEC 15420**. Convém que o ISBN seja exibido em forma de leitura humana **imediatamente acima** do símbolo de código de barras. Deve ser impresso na **parte inferior da quarta capa**, se possível, e/ou no **local equivalente da sobrecapa** (se houver); se nenhuma dessas posições for possível, em alguma outra posição proeminente no exterior da publicação. (ABNT NBR ISO 2108:2024, seção 6.2.2, p. 7).
- `[OBRIGATÓRIO]` **Publicações digitais com exibição visual (p. ex. *online* ou CD-ROM):** O ISBN deve aparecer na página ou tela que exibe o título ou seu equivalente (por exemplo, a tela inicial exibida quando o conteúdo é acessado pela primeira vez e/ou a tela que carrega o aviso de direitos autorais). (ABNT NBR ISO 2108:2024, seção 6.3.1, p. 7).
- `[OBRIGATÓRIO]` **Suportes não impressos em objeto físico (p. ex. CD, DVD ou disco *Blu-ray*):** O ISBN deve ser exibido em quaisquer rótulos permanentemente afixados ao objeto; se não for possível exibi-lo no objeto ou no seu rótulo, deve ser exibido na **parte inferior da parte de trás** de qualquer embalagem permanente (por exemplo, caixa, invólucro ou quadro). (ABNT NBR ISO 2108:2024, seção 6.3.2, p. 7).
- `[RECOMENDADO]` **Metadados e texto em suportes digitais:** Convém que o ISBN seja incluído em quaisquer metadados incorporados na publicação, bem como colocado visivelmente no texto. (ABNT NBR ISO 2108:2024, seção 6.3.3, p. 7).
- `[RECOMENDADO]` / `[OBRIGATÓRIO]` **Exibição de vários ISBN:** Quando os ISBN de diferentes suportes de uma publicação aparecerem juntos na publicação, convém que os ISBN individuais sejam listados **um acima do outro** na página de direitos autorais. Cada ISBN em uma lista de ISBN múltiplos **deve ser qualificado por informações sobre o suporte específico** ao qual se refere. (ABNT NBR ISO 2108:2024, seção 6.4, p. 8).

### 6.2 Administração do sistema ISBN (Seção 7)
- `[NOTA]` Os detalhes da Autoridade de Registro constam em `https://www.iso.org/maintenance_agencies.html`. (ABNT NBR ISO 2108:2024, seção 7, p. 8).
- `[OBRIGATÓRIO]` O sistema ISBN deve ser supervisionado, coordenado e administrado por uma Autoridade de Registro cujas tarefas e serviços estejam descritos no Anexo B. (ABNT NBR ISO 2108:2024, seção 7, p. 8).
