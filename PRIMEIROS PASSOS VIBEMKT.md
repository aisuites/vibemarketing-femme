## **1️⃣ Quem usa e como isso impacta o desenho**

Você disse: **Marketing FEMME \+ outros departamentos internos (treinamento, qualidade, etc.)**.

Isso já indica que a plataforma não é “só marketing”, é um **hub corporativo de conhecimento \+ geração de material**.

Sugestão de perfis iniciais:

* **Admin Global (TI / Produto / Dono do sistema)**

  * Cria usuários, ajusta integrações, vê tudo.

* **Gestor de Marketing (estratégico)**

  * Edita a base de conhecimento completa (institucional \+ campanhas \+ dados).

  * Configura ferramentas/LLMs (ex.: permite ou não certos tipos de geração).

  * Aprova conteúdos finais para uso oficial.

* **Equipe de Marketing (operacional)**

  * Alimenta base (campanhas, referências, textos).

  * Gera conteúdos (posts, relatórios, roteiros).

  * Envia materiais para aprovação.

* **Treinamento**

  * Usa base para gerar: roteiros de treinamento, apresentações internas, trilhas, quizzes, etc.

  * Consulta relatórios e insights.

* **Qualidade / Compliance**

  * Revisão de tom, adequação regulatória.

  * Pode ter poder de “bloquear/ajustar” certos conteúdos ou campos da base.

Mais pra frente a gente pode granular permissões por “tipo de ferramenta” (ex.: só marketing pode gerar peças externas).

**Decisão que vamos precisar logo, mas não agora:**  
 Se o login vai integrar com SSO do FEMME (ex.: AD / Google / outro) ou se será um cadastro independente.

---

## **2️⃣ Dois “posicionamentos”: Externo x Interno**

Você quer começar com **dois focos**:

* **Comunicação Externa (mercado)**  
   Posts, campanhas, mídia, landing pages, mídia paga, etc.

* **Comunicação Interna (colaboradores / cultura / treinamento)**  
   Comunicados internos, apresentações, jornadas, materiais de treinamento.

Isso pode ser traduzido na plataforma como:

Cada conteúdo / ferramenta / bloco de conhecimento sempre pertence a um **“Contexto de Comunicação”**:

* `contexto = EXTERNO`

* `contexto = INTERNO`

Isso afeta:

* Base de conhecimento (pode ter campos específicos por contexto).

* Tom de voz (externo mais “branding”; interno pode ser mais técnico/operacional).

* Workflow (talvez Qualidade seja mais crítica em externo).

* Relatórios (ex.: quantos conteúdos internos x externos gerados).

---

## **3️⃣ Base de Conhecimento no MVP: tudo entra, mas em camada “Núcleo”**

Você quer **todas as áreas já estruturadas**, mas com **profundidade menor no começo**.  
 Então o desenho pode ser assim:

### **3.1. Blocos da Base de Conhecimento**

1. **Bloco Institucional**

   * Quem é o FEMME

   * Missão, visão, propósito

   * Público-alvo (com segmentações principais)

   * Posicionamento de mercado

   * Concorrência e diferenciais

2. **Bloco de Identidade de Marca**

   * Paletas de cor

   * Tipografia

   * Logo(s)

   * Exemplos visuais (posts, artes aprovadas)

3. **Bloco de Comunicação**

   * Mensagens-chave

   * Guidelines de tom de voz (externo e interno)

   * Campanhas ativas (nome, objetivo, período, público, canal)

   * Exemplos de textos aprovados

4. **Bloco de Dados e Resultados**

   * Métricas básicas por enquanto:

     * Exames por período

     * Exames por unidade

     * Top exames / linhas de serviço

     * Alguma visão simples de atendimento (ex.: motivos mais comuns)

### **3.2. Profundidade por camadas**

Pra manter MVP viável:

* **Camada Núcleo (MVP)**  
   Campos essenciais, que garantem:

  * IA consegue entender *quem é o FEMME*

  * IA entende tom, público e identidade visual

  * IA tem algum dado real pra gerar insight simples

* **Camada Avançada (Fase 2\)**

  * Mais detalhamento de jornada por persona

  * Regras de mídia por canal

  * Segmentações avançadas

  * Modelos de relatórios complexos e insights mais sofisticados

---

## **4️⃣ Workflow de aprovação (obrigatório, por sua decisão)**

Como você já cravou que **deve haver aprovação**, eu sugeriria começar com um fluxo simples, mas bem definido:

### **4.1. Status de conteúdo gerado**

Para qualquer coisa gerada (texto, imagem, apresentação, relatório que vá “pro mundo”):

* `rascunho` – acabou de ser gerado pela IA ou pelo usuário

* `em_revisao` – alguém pediu revisão (marketing, qualidade, treinamento)

* `aprovado` – pode ser usado/baixado/encaminhado oficialmente

* `reprovado` – não usar; manter apenas para histórico/aprendizado

### **4.2. Regras simples de quem pode o quê (versão inicial)**

* Qualquer usuário autorizado gera (rascunho).

* Marketing \+ Treinamento podem enviar para revisão.

* Marketing Estratégico e/ou Qualidade podem marcar como **aprovado**.

* Tudo fica logado (quem aprovou o quê, quando).

Mais pra frente podemos tratar “tipos de conteúdo” com regras distintas, mas não pra MVP.

---

## **5️⃣ Dados e integrações já no MVP (mesmo que superficial)**

Você deixou claro:

“Mesmo que superficial, é muito importante já iniciar com algum tipo de análise e integração com banco de dados.”

Então o desenho macro da **camada de dados** deve ser:

* **Fonte de dados**:

  * Banco(s) interno(s) FEMME (exames, unidades, faturamento básico).

  * Salesforce (se for usado pra leads, oportunidades, relacionamento).

  * Sistema interno de atendimento (motivos de contato / NPS / etc.).

* **Camada de extração**:

  * APIs / consultas SQL em banco de leitura / views específicas.

  * Orquestração pode ser:

    * direto pelo backend da plataforma (Django, por exemplo) **\+**

    * n8n para fluxos mais pesados, rotinas agendadas e integrações complexas.

* **Camada de transformação simples (MVP)**:

  * Agregações básicas:

    * Exames por período (mês, trimestre, ano).

    * Exames por unidade.

    * Top 10 exames em volume.

  * Tudo salvo em tabelas de “resumo” para não precisar bater no OLTP toda hora.

* **Exposição para IA**:

  * A ferramenta oferece ao LLM **resumos e highlights** em vez do bruto.

  * Exemplos:

    * “No último trimestre, os exames mais realizados foram X, Y, Z…”

    * “A unidade A teve crescimento de X% em exames preventivos…”

---

## **6️⃣ Integrações, LLMs e n8n**

Você já sinalizou claramente:

“Haverá integração com banco de dados externo, aplicações externas como Sales Force e sistema interno do FEMME. Além de uso de LLMs e possivelmente n8n.”

Macro de arquitetura (bem alto nível):

* **Frontend**: app web (ex.: Django \+ HTML/CSS/JS ou SPA) acessado pelo time FEMME.

* **Backend**: API própria (Django/DRF ou similar) com:

  * Gestão de usuários e permissões

  * CRUD da base de conhecimento

  * Orquestração básica de requisições à IA

  * API interna para o painel de relatórios

* **Camada IA**:

  * Serviço que fala com a API da OpenAI (pode ser um módulo dentro do backend ou microserviço separado).

  * Controle de prompts, modelos, temperatura, logs, tokens etc.

* **Camada de Integração (n8n \+ serviços)**:

  * n8n como “hub” para:

    * Puxar dados periódicos do Salesforce

    * Sincronizar dados do sistema interno

    * Gerar arquivos (PDF, PPTX) quando o fluxo ficar mais complexo

    * Disparar notificações (e-mail, Slack, etc.)

* **Banco(s)**:

  * Banco da aplicação (usuários, KB, workflows, logs).

  * Acesso a bancos externos de produção via views / replicas / APIs — idealmente **apenas leitura**.

## **🔷 Entidade central**

Pensa em um **“Workspace FEMME – Brand & Data Core”** com blocos organizados.

Cada bloco é um grupo de informações que a IA vai usar como contexto.

Campos base em tudo:

* `id`

* `nome_workspace` (ex.: “FEMME – Global”)

* `contextos`: `EXTERNO`, `INTERNO` ou ambos

* `departamentos_envoldidos`: Marketing, Treinamento, Qualidade…

* `status`: rascunho / em\_edição / ativo

---

## **1\) Bloco INSTITUCIONAL & POSICIONAMENTO**

**Objetivo:** contar “quem é o FEMME” de forma estruturada.

Campos **Nível 1 (MVP)**:

* `descricao_resumida` – 1–2 parágrafos

* `missao`

* `visao`

* `proposito`

* `pilares_estrategicos` – lista curta (3–7 itens)

* `diferenciais_principais` – lista

Campos **Nível 2 (para aprofundar depois)**:

* `historia_resumida`

* `concorrentes_diretos`

* `concorrentes_indiretos`

* `o_que_nunca_dizer` (frases proibidas)

* `sensibilidades` (temas delicados: preço, exames específicos etc.)

---

## **2\) Bloco PÚBLICOS & JORNADAS**

**Objetivo:** dar clareza de para quem se fala e em que momentos.

### **Nível 1 (MVP)**

* `segmentos_principais`  
   Ex.: “Mulheres 25–45 exame preventivo”, “Gestantes”, “Planos de saúde”, etc.

* Para cada segmento:

  * `descricao_segmento`

  * `principais_dores`

  * `principais_objetivos`

  * `linguagem_recomendada` (mais técnica / mais acolhedora / etc.)

### **Nível 2**

* `jornadas` por segmento (descoberta → agendamento → exame → resultado → retorno)

* Pontos de atenção por jornada (ex.: “não gerar expectativa de resultado”)

---

## **3\) Bloco TOM DE VOZ & DIRETRIZES DE COMUNICAÇÃO**

Aqui entra forte a divisão **EXTERNO x INTERNO**.

### **3.1. Campo base**

* `tom_geral`: ex.: técnico \+ humano \+ acolhedor

### **3.2. Tom EXTERNO (Mercado)**

* `tom_externo_descricao`

* `frases_ancora_externo` (ex.: “cuidado especializado para a saúde da mulher”)

* `nao_usar_externo` (palavras / abordagens vetadas)

* `grau_tecnicidade_externo` (enum: baixo/médio/alto)

### **3.3. Tom INTERNO (Colaboradores)**

* `tom_interno_descricao`

* `objetivo_comunicacao_interna` (engajamento, alinhamento, cultura…)

* `nao_usar_interno`

* `nivel_transparencia` (ex.: sempre explicar contexto de metas, números etc.)

---

## **4\) Bloco IDENTIDADE VISUAL**

Essa parte a IA usa tanto para **imagens** quanto para coerência textual.

### **Nível 1 (MVP)**

* `paleta_principal` – lista de cores (hex \+ uso principal)

* `paleta_secundaria`

* `tipografia_titulos`

* `tipografia_texto`

* `logos` (referência para upload / URL \+ descrição de uso)

* `estilo_imagens` (ex.: realista / clean / médico / poucas cores / etc.)

### **Nível 2**

* `componentes_visuais_repetidos` (ex.: semicircunferência, curva, selo etc.)

* `regras_de_uso_logo` (não distorcer, margem de segurança, fundo recomendado)

* `exemplos_referencia` (links / IDs internos de peças aprovadas)

---

## **5\) Bloco CANAIS & FORMATOS**

**Objetivo:** ensinar à IA que tipo de peça existe e como cada canal funciona.

### **Nível 1 (MVP)**

Para cada canal (Instagram, Site, E-mail interno, Cartaz físico, TV interna, etc.):

* `nome_canal`

* `objetivo_canal`

* `publico_principal`

* `formatos_usados`  
   Ex.: post feed, carrossel, reels, stories, comunicado interno, banner…

### **Nível 2**

* `frequencia_recomendada`

* `regras_especificas` (ex.: não falar de preço no canal X)

* `exemplos_boas_praticas` (IDs/links)

---

## **6\) Bloco DADOS & INSIGHTS (MVP já com camada simples)**

Esse bloco não é o banco transacional em si, é o **resumo “mastigado”** para IA e humanos.

### **Nível 1 (MVP)**

* `periodo_referencia` (ex.: “últimos 3 meses”)

* `top_exames_por_volume` (lista: exame \+ volume \+ variação)

* `exames_em_crescimento` (lista resumida)

* `exames_em_queda` (lista resumida)

* `unidades_com_maior_crescimento`

* `principais_motivos_atendimento` (top 5\)

* `observacoes_estrategicas` – texto curto que pode ser alimentado por humano \+ IA

Esses campos podem ser:

* preenchidos automaticamente via integração (n8n \+ bancos)

* revisados/ajustados manualmente (marketing pode corrigir texto final)

### **Nível 2**

* Segmentação por convênio, faixa etária, tipo de exame, etc.

* KPIs mais complexos (taxa de conversão, no-show, etc.)

---

## **7\) Bloco CAMPANHAS (pode ser módulo separado, mas já previsto)**

Mesmo no MVP vale ter uma estrutura mínima, porque isso conversa DIRETO com as ferramentas.

### **Nível 1 (MVP)**

* `nome_campanha`

* `tipo` (externa / interna / mista)

* `objetivo`

* `publico_foco`

* `periodo`

* `mensagem_central`

* `canais_principais`

* `status` (planejada / ativa / encerrada)

Mais pra frente:

* resultados da campanha, aprendizados, etc.

---

## **8\) Como isso ajuda a IA (já pensando na frente)**

Quando o usuário pedir algo, por exemplo:

“Gerar um post para campanha de prevenção de câncer de colo de útero para Instagram”

O sistema consegue montar o contexto assim:

* Puxa do **Bloco Institucional & Posicionamento** → quem é o FEMME.

* Puxa do **Bloco Públicos & Jornadas** → qual segmento é relevante.

* Puxa do **Bloco Tom de Voz EXTERNO** → jeito certo de falar.

* Puxa do **Bloco Identidade Visual** → briefing visual para imagem.

* Puxa do **Bloco Canais & Formatos** → regras de Instagram.

* Puxa do **Bloco Campanhas** → dados específicos da campanha se houver.

* Puxa do **Bloco Dados & Insights** → se quiser amarrar em números reais.

Tudo isso empacotado num prompt estruturado.

# **🔷 TELA 1 — Configurar Base FEMME (MVP)**

Objetivo da tela: permitir que o Marketing configure rapidamente o “coração” da plataforma: quem é o FEMME, como fala, para quem fala e como parece.

---

# **SEÇÃO A — Institucional & Posicionamento**

### **A.1 – Descrição resumida do FEMME**

* **Campo:** `descricao_resumida`

* **Tipo:** texto longo

* **Placeholder:**  
   “Somos a maior referência em saúde da mulher, com foco em acolhimento, qualidade e precisão diagnóstica...”

* **Propósito:** dar à IA um entendimento claro e rápido do FEMME.

---

### **A.2 – Missão**

* **Campo:** `missao`

* **Tipo:** texto curto

### **A.3 – Visão**

* **Campo:** `visao`

* **Tipo:** texto curto

### **A.4 – Propósito**

* **Campo:** `proposito`

* **Tipo:** texto curto

---

### **A.5 – Pilares Estratégicos**

* **Campo:** `pilares_estrategicos[]`

* **Tipo:** lista dinâmica

* **Exemplo:**

  * Excelência médica

  * Acolhimento humanizado

  * Prevenção e educação em saúde

---

### **A.6 – Diferenciais do FEMME**

* **Campo:** `diferenciais[]`

* **Tipo:** lista dinâmica

* **Exemplo:**

  * Especialistas em saúde da mulher

  * Estrutura moderna

  * Atendimento acolhedor

---

---

# **SEÇÃO B — Públicos & Segmentos**

Aqui não vamos entrar em “jornada completa” ainda. Só nos segmentos principais para a IA entender público e tom.

### **B.1 – Segmentos Principais**

Lista onde o usuário adiciona perfis como:

* Gestantes

* Mulheres 25–45

* Convênios corporativos

* Colaboradores internos

* Médicas e médicas parceiras

#### **Campos por segmento:**

* `nome_segmento`

* `descricao_segmento` (curta)

* `principais_dores[]`

* `objetivos[]`

* `linguagem_recomendada`  
   (opções: mais técnica / mais acolhedora / neutra / simples)

*Obs.: já estruturado para mapear EXTERNO x INTERNO depois.*

---

---

# **SEÇÃO C — Tom de Voz (Externo & Interno)**

Aqui entram os campos essenciais para direcionar todo conteúdo gerado.

---

## **C.1 – Tom Externo (Mercado)**

* **`tom_externo_descricao`**  
   Texto curto explicando o tom:  
   “Acolhedor, técnico sem ser frio, confiante, humano…”

* **`frases_ancora_externo[]`**  
   Exemplo: “Cuidar da saúde da mulher com excelência e acolhimento.”

* **`nao_usar_externo[]`**  
   Ex.:

  * Não usar termos alarmistas

  * Não prometer resultados de exames

  * Não falar de preços diretamente

* **`grau_tecnicidade_externo`**  
   Opções:

  * Baixo (popular)

  * Médio (técnico acessível)

  * Alto (mais científico)

---

## **C.2 – Tom Interno (Colaboradores)**

* **`tom_interno_descricao`**  
   Como deve ser a comunicação interna (explicativa, motivadora, clara, confiável...)

* **`objetivos_comunicacao_interna[]`**  
   Ex.:

  * Engajar

  * Alinhar cultura

  * Informar mudanças

* **`nao_usar_interno[]`**  
   Ex.:

  * Não usar termos ameaçadores (“meta ou desligamento”)

  * Evitar excesso de jargão técnico

* **`nivel_transparencia_interno`**  
   Opções:

  * Alta

  * Média

  * Baixa (não recomendado, apenas se houver políticas internas)

---

---

# **SEÇÃO D — Identidade Visual (MVP)**

### **D.1 – Paleta de cores**

* `paleta_principal[]`  
   Cada item: cor (hex) \+ descrição de uso (ex.: “\#00A4EF – cor institucional principal”)

* `paleta_secundaria[]`

---

### **D.2 – Tipografia**

* `tipografia_titulos`

  * Ex.: Montserrat Bold

* `tipografia_texto`

  * Ex.: Open Sans Regular

---

### **D.3 – Logo(s)**

Upload de arquivos ou URLs internas.

Campos:

* `logo_principal` (upload)

* `versoes_logo[]` (horizontal, vertical, monocromático)

---

### **D.4 – Estilo Visual de Imagens**

Campos:

* `estilo_imagens_descricao`  
   Ex.: “Clean, humanizado, ambientes clínicos, tons claros”

* `componentes_visuais[]`  
   Ex.:

  * curvas suaves

  * fundo branco

  * selo institucional

* `imagens_referencia[]` (upload múltiplo)

---

---

# **🔷 Resultado final da primeira tela (MVP)**

O usuário FEMME verá **quatro blocos, bem organizados e enxutos**, cada um com campos essenciais.  
 Isso é suficiente para:

* IA entender quem é o FEMME,

* definir tom de voz externo/interno,

* compreender os públicos,

* e usar identidade visual nas ferramentas.

**Esses quatro blocos formam o “coração”**.

Pensando no que você já me contou (Python \+ Django, integração com IA, crescimento futuro), eu seguiria **nesta ordem**:

1. **Blueprint de dados (modelo conceitual / tabelas e relações)**  
    → Pra garantir que a estrutura faz sentido de negócio (sem ainda travar em sintaxe de framework).

2. **Tradução desse blueprint para `Django models`**  
    → Porque isso já te dá algo “codável”: migrations, admin, forms, API depois.

3. **JSON de configuração / schema** (mais pra frente)  
    → Pra padronizar como esses dados são enviados para a IA e para integrações externas.

Então, o **mais indicado agora** é:  
 👉 **fazer o blueprint de dados e já mostrar como isso vira `models.py` em Django.**

Vou seguir assim e já te entregar os dois em conjunto:

---

## **1️⃣ Blueprint de dados (versão simplificada, só para a PRIMEIRA TELA)**

### **Entidade principal**

**BrandCore** (o “coração FEMME”)

* id

* nome (ex.: “FEMME Global”)

* descricao\_resumida

* missao

* visao

* proposito

* criado\_em

* atualizado\_em

**PilarEstrategico**

* id

* brand\_core (FK → BrandCore)

* titulo

* ordem

**Diferencial**

* id

* brand\_core (FK)

* descricao

* ordem

**SegmentoPublico**

* id

* brand\_core (FK)

* nome\_segmento

* descricao\_segmento

* linguagem\_recomendada (choice: TECNICA / ACOLHEDORA / NEUTRA / SIMPLES)

**SegmentoDor**

* id

* segmento (FK → SegmentoPublico)

* descricao

**SegmentoObjetivo**

* id

* segmento (FK → SegmentoPublico)

* descricao

**TomVoz**

* id

* brand\_core (FK)

* tipo (choice: EXTERNO / INTERNO)

* descricao

* grau\_tecnicidade (só p/ EXTERNO – opcional)

* nivel\_transparencia (só p/ INTERNO – opcional)

**TomVozFraseAncora**

* id

* tom\_voz (FK)

* texto

**TomVozNaoUsar**

* id

* tom\_voz (FK)

* texto

**IdentidadeVisual**

* id

* brand\_core (FK)

* estilo\_imagens\_descricao

* tipografia\_titulos

* tipografia\_texto

**CorIdentidade**

* id

* identidade (FK → IdentidadeVisual)

* hex

* nome\_uso (ex.: “Cor institucional principal”)

* tipo (choice: PRINCIPAL / SECUNDARIA)

**ImagemReferencia**

* id

* identidade (FK)

* arquivo / url

* descricao

Isso cobre **tudo da primeira tela**: institucional, públicos, tom de voz, identidade visual.

---

## **2️⃣ Tradução para Django (`models.py`, esqueleto)**

`from django.db import models`

`class BrandCore(models.Model):`  
    `nome = models.CharField(max_length=255)`  
    `descricao_resumida = models.TextField(blank=True)`  
    `missao = models.TextField(blank=True)`  
    `visao = models.TextField(blank=True)`  
    `proposito = models.TextField(blank=True)`  
    `criado_em = models.DateTimeField(auto_now_add=True)`  
    `atualizado_em = models.DateTimeField(auto_now=True)`

    `def __str__(self):`  
        `return self.nome`

`class PilarEstrategico(models.Model):`  
    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="pilares")`  
    `titulo = models.CharField(max_length=255)`  
    `ordem = models.PositiveIntegerField(default=0)`

    `class Meta:`  
        `ordering = ["ordem"]`

    `def __str__(self):`  
        `return f"{self.brand_core.nome} – {self.titulo}"`

`class Diferencial(models.Model):`  
    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="diferenciais")`  
    `descricao = models.CharField(max_length=255)`  
    `ordem = models.PositiveIntegerField(default=0)`

    `class Meta:`  
        `ordering = ["ordem"]`

    `def __str__(self):`  
        `return self.descricao`

`class SegmentoPublico(models.Model):`  
    `LINGUAGEM_CHOICES = [`  
        `("TECNICA", "Mais técnica"),`  
        `("ACOLHEDORA", "Mais acolhedora"),`  
        `("NEUTRA", "Neutra"),`  
        `("SIMPLES", "Simples e popular"),`  
    `]`

    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="segmentos")`  
    `nome_segmento = models.CharField(max_length=255)`  
    `descricao_segmento = models.TextField(blank=True)`  
    `linguagem_recomendada = models.CharField(`  
        `max_length=20, choices=LINGUAGEM_CHOICES, default="ACOLHEDORA"`  
    `)`

    `def __str__(self):`  
        `return self.nome_segmento`

`class SegmentoDor(models.Model):`  
    `segmento = models.ForeignKey(SegmentoPublico, on_delete=models.CASCADE, related_name="dores")`  
    `descricao = models.CharField(max_length=255)`

    `def __str__(self):`  
        `return self.descricao`

`class SegmentoObjetivo(models.Model):`  
    `segmento = models.ForeignKey(SegmentoPublico, on_delete=models.CASCADE, related_name="objetivos")`  
    `descricao = models.CharField(max_length=255)`

    `def __str__(self):`  
        `return self.descricao`

`class TomVoz(models.Model):`  
    `TIPO_CHOICES = [`  
        `("EXTERNO", "Externo (mercado)"),`  
        `("INTERNO", "Interno (colaboradores)"),`  
    `]`  
    `GRAU_TECNICIDADE_CHOICES = [`  
        `("BAIXO", "Baixo (popular)"),`  
        `("MEDIO", "Médio (técnico acessível)"),`  
        `("ALTO", "Alto (científico)"),`  
    `]`  
    `NIVEL_TRANSPARENCIA_CHOICES = [`  
        `("BAIXO", "Baixo"),`  
        `("MEDIO", "Médio"),`  
        `("ALTO", "Alto"),`  
    `]`

    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="tons_voz")`  
    `tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)`  
    `descricao = models.TextField(blank=True)`

    `grau_tecnicidade = models.CharField(`  
        `max_length=10,`  
        `choices=GRAU_TECNICIDADE_CHOICES,`  
        `blank=True,`  
    `)`  
    `nivel_transparencia = models.CharField(`  
        `max_length=10,`  
        `choices=NIVEL_TRANSPARENCIA_CHOICES,`  
        `blank=True,`  
    `)`

    `def __str__(self):`  
        `return f"{self.brand_core.nome} – {self.get_tipo_display()}"`

`class TomVozFraseAncora(models.Model):`  
    `tom_voz = models.ForeignKey(TomVoz, on_delete=models.CASCADE, related_name="frases_ancora")`  
    `texto = models.CharField(max_length=255)`

    `def __str__(self):`  
        `return self.texto`

`class TomVozNaoUsar(models.Model):`  
    `tom_voz = models.ForeignKey(TomVoz, on_delete=models.CASCADE, related_name="nao_usar")`  
    `texto = models.CharField(max_length=255)`

    `def __str__(self):`  
        `return self.texto`

`class IdentidadeVisual(models.Model):`  
    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="identidade_visual")`  
    `estilo_imagens_descricao = models.TextField(blank=True)`  
    `tipografia_titulos = models.CharField(max_length=255, blank=True)`  
    `tipografia_texto = models.CharField(max_length=255, blank=True)`

    `def __str__(self):`  
        `return f"Identidade visual – {self.brand_core.nome}"`

`class CorIdentidade(models.Model):`  
    `TIPO_CHOICES = [`  
        `("PRINCIPAL", "Principal"),`  
        `("SECUNDARIA", "Secundária"),`  
    `]`

    `identidade = models.ForeignKey(IdentidadeVisual, on_delete=models.CASCADE, related_name="cores")`  
    `hex = models.CharField(max_length=7)  # ex: #FFFFFF`  
    `nome_uso = models.CharField(max_length=255, blank=True)`  
    `tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default="PRINCIPAL")`

    `def __str__(self):`  
        `return f"{self.hex} ({self.nome_uso})"`

`class ImagemReferencia(models.Model):`  
    `identidade = models.ForeignKey(IdentidadeVisual, on_delete=models.CASCADE, related_name="imagens_referencia")`  
    `arquivo = models.ImageField(upload_to="identidade_femme/referencias/", blank=True, null=True)`  
    `url = models.URLField(blank=True)`  
    `descricao = models.CharField(max_length=255, blank=True)`

    `def __str__(self):`  
        `return self.descricao or (self.url or "Imagem referência")`

Obs.: estou assumindo que você já tem ou terá um `User` separado; depois ligamos `BrandCore` a “quem pode editar/ver” (perfis do FEMME).

Perfeito, então vou “amarrar” o que a gente já tem em duas coisas bem práticas:

1. **Como isso vira tela de preenchimento (UI/admin) no MVP**

2. **Como isso vira um JSON limpinho para ser usado pela IA**

---

## **1️⃣ Como transformar os models na tela “Configurar Base FEMME”**

Para o MVP, você pode ir em duas camadas:

* **Camada 1 – Django Admin bem organizado** (pra já começar a alimentar a base)

* **Camada 2 – Tela própria “bonitinha” depois** (HTML/JS/SPA, etc.)

### **1.1. Django Admin com inlines (rápido e funcional)**

A ideia é:

* Você edita **BrandCore**,

* E dentro dele, na mesma página do admin, já edita pilares, diferenciais, segmentos, tom de voz, identidade visual etc.

Exemplo de `admin.py`:

`from django.contrib import admin`  
`from .models import (`  
    `BrandCore, PilarEstrategico, Diferencial,`  
    `SegmentoPublico, SegmentoDor, SegmentoObjetivo,`  
    `TomVoz, TomVozFraseAncora, TomVozNaoUsar,`  
    `IdentidadeVisual, CorIdentidade, ImagemReferencia`  
`)`

`class PilarEstrategicoInline(admin.TabularInline):`  
    `model = PilarEstrategico`  
    `extra = 1`

`class DiferencialInline(admin.TabularInline):`  
    `model = Diferencial`  
    `extra = 1`

`class SegmentoDorInline(admin.TabularInline):`  
    `model = SegmentoDor`  
    `extra = 1`

`class SegmentoObjetivoInline(admin.TabularInline):`  
    `model = SegmentoObjetivo`  
    `extra = 1`

`class SegmentoPublicoInline(admin.StackedInline):`  
    `model = SegmentoPublico`  
    `extra = 1`  
    `show_change_link = True`

`class TomVozFraseAncoraInline(admin.TabularInline):`  
    `model = TomVozFraseAncora`  
    `extra = 1`

`class TomVozNaoUsarInline(admin.TabularInline):`  
    `model = TomVozNaoUsar`  
    `extra = 1`

`class TomVozInline(admin.StackedInline):`  
    `model = TomVoz`  
    `extra = 0`  
    `show_change_link = True`

`class CorIdentidadeInline(admin.TabularInline):`  
    `model = CorIdentidade`  
    `extra = 2`

`class ImagemReferenciaInline(admin.TabularInline):`  
    `model = ImagemReferencia`  
    `extra = 1`

`class IdentidadeVisualInline(admin.StackedInline):`  
    `model = IdentidadeVisual`  
    `extra = 0`  
    `show_change_link = True`

`@admin.register(BrandCore)`  
`class BrandCoreAdmin(admin.ModelAdmin):`  
    `list_display = ("nome", "criado_em", "atualizado_em")`  
    `search_fields = ("nome", "descricao_resumida")`  
    `inlines = [`  
        `PilarEstrategicoInline,`  
        `DiferencialInline,`  
        `SegmentoPublicoInline,`  
        `TomVozInline,`  
        `IdentidadeVisualInline,`  
    `]`

`# Registros que podem ser editados em telas próprias, se necessário`  
`@admin.register(SegmentoPublico)`  
`class SegmentoPublicoAdmin(admin.ModelAdmin):`  
    `list_display = ("nome_segmento", "brand_core", "linguagem_recomendada")`  
    `inlines = [SegmentoDorInline, SegmentoObjetivoInline]`

`@admin.register(IdentidadeVisual)`  
`class IdentidadeVisualAdmin(admin.ModelAdmin):`  
    `list_display = ("brand_core", "tipografia_titulos", "tipografia_texto")`  
    `inlines = [CorIdentidadeInline, ImagemReferenciaInline]`

Com isso, você já consegue:

* Criar 1 registro de **BrandCore** (“FEMME Global”)

* Preencher tudo que definimos na primeira tela diretamente pelo admin

* Ir testando a IA com dados reais, mesmo antes do front final

Depois, quando fizer o front próprio, ele só vai bater nas mesmas tabelas.

---

## **2️⃣ Como transformar BrandCore em contexto para IA (JSON)**

Agora vem a parte que interessa pro “cérebro” da plataforma:  
 dado um `BrandCore`, como eu monto um **JSON organizado** para passar para o LLM?

### **2.1. Estrutura sugerida de JSON**

Algo assim:

`{`  
  `"brand": {`  
    `"name": "FEMME",`  
    `"summary": "...",`  
    `"mission": "...",`  
    `"vision": "...",`  
    `"purpose": "...",`  
    `"pillars": ["...", "..."],`  
    `"differentials": ["...", "..."]`  
  `},`  
  `"audience_segments": [`  
    `{`  
      `"name": "Gestantes",`  
      `"description": "...",`  
      `"pain_points": ["...", "..."],`  
      `"goals": ["...", "..."],`  
      `"recommended_tone": "ACOLHEDORA"`  
    `}`  
  `],`  
  `"tone_of_voice": {`  
    `"external": {`  
      `"description": "...",`  
      `"anchor_phrases": ["...", "..."],`  
      `"dont_use": ["...", "..."],`  
      `"technical_level": "MEDIO"`  
    `},`  
    `"internal": {`  
      `"description": "...",`  
      `"anchor_phrases": [],`  
      `"dont_use": ["...", "..."],`  
      `"transparency_level": "ALTO"`  
    `}`  
  `},`  
  `"visual_identity": {`  
    `"typography": {`  
      `"titles": "Montserrat",`  
      `"body": "Open Sans"`  
    `},`  
    `"colors": {`  
      `"primary": [`  
        `{"hex": "#00A4EF", "usage": "principal"},`  
        `...`  
      `],`  
      `"secondary": [`  
        `{"hex": "#F5F5F5", "usage": "fundo suave"}`  
      `]`  
    `},`  
    `"style_description": "...",`  
    `"reference_images": [`  
      `{"url": "https://...", "description": "..."}`  
    `]`  
  `}`  
`}`

### **2.2. Função Python para gerar esse JSON a partir do Django**

Algo como um pequeno “serviço”:

`# services/brandcore_context.py`

`from .models import BrandCore, TomVoz`

`def build_brandcore_context(brand_core: BrandCore) -> dict:`  
    `# Tons de voz`  
    `tom_externo = brand_core.tons_voz.filter(tipo="EXTERNO").first()`  
    `tom_interno = brand_core.tons_voz.filter(tipo="INTERNO").first()`  
    `identidade = brand_core.identidade_visual.first()`

    `context = {`  
        `"brand": {`  
            `"name": brand_core.nome,`  
            `"summary": brand_core.descricao_resumida,`  
            `"mission": brand_core.missao,`  
            `"vision": brand_core.visao,`  
            `"purpose": brand_core.proposito,`  
            `"pillars": [p.titulo for p in brand_core.pilares.all()],`  
            `"differentials": [d.descricao for d in brand_core.diferenciais.all()],`  
        `},`  
        `"audience_segments": [`  
            `{`  
                `"name": s.nome_segmento,`  
                `"description": s.descricao_segmento,`  
                `"pain_points": [d.descricao for d in s.dores.all()],`  
                `"goals": [o.descricao for o in s.objetivos.all()],`  
                `"recommended_tone": s.linguagem_recomendada,`  
            `}`  
            `for s in brand_core.segmentos.all()`  
        `],`  
        `"tone_of_voice": {`  
            `"external": _build_tone_block(tom_externo),`  
            `"internal": _build_tone_block(tom_interno),`  
        `},`  
        `"visual_identity": _build_visual_identity_block(identidade),`  
    `}`

    `return context`

`def _build_tone_block(tom: TomVoz | None) -> dict | None:`  
    `if not tom:`  
        `return None`

    `return {`  
        `"description": tom.descricao,`  
        `"anchor_phrases": [f.texto for f in tom.frases_ancora.all()],`  
        `"dont_use": [n.texto for n in tom.nao_usar.all()],`  
        `"technical_level": tom.grau_tecnicidade or None,`  
        `"transparency_level": tom.nivel_transparencia or None,`  
    `}`

`def _build_visual_identity_block(identidade) -> dict | None:`  
    `if not identidade:`  
        `return None`

    `primary_colors = []`  
    `secondary_colors = []`

    `for cor in identidade.cores.all():`  
        `target = primary_colors if cor.tipo == "PRINCIPAL" else secondary_colors`  
        `target.append({`  
            `"hex": cor.hex,`  
            `"usage": cor.nome_uso,`  
        `})`

    `return {`  
        `"typography": {`  
            `"titles": identidade.tipografia_titulos,`  
            `"body": identidade.tipografia_texto,`  
        `},`  
        `"colors": {`  
            `"primary": primary_colors,`  
            `"secondary": secondary_colors,`  
        `},`  
        `"style_description": identidade.estilo_imagens_descricao,`  
        `"reference_images": [`  
            `{`  
                `"url": img.url or (img.arquivo.url if img.arquivo else None),`  
                `"description": img.descricao,`  
            `}`  
            `for img in identidade.imagens_referencia.all()`  
        `],`  
    `}`

Com isso você consegue:

* Em qualquer endpoint de geração (texto, imagem, etc.), fazer algo como:

`from .services.brandcore_context import build_brandcore_context`

`def gerar_conteudo(request):`  
    `brand_core = BrandCore.objects.get(nome="FEMME Global")  # ou via config/tenant`  
    `brand_context = build_brandcore_context(brand_core)`

    `# montar o prompt usando brand_context`  
    `# enviar para OpenAI`

---

## **3️⃣ O que isso destrava a partir de agora**

Com **models \+ admin \+ função de contexto**, você já tem:

* Onde o FEMME vai alimentar a base

* Como isso será guardado em estrutura escalável

* Como extrair isso em formato perfeito para IA

Os próximos blocos naturais são:

1. **Área de Ferramentas**:

   * Ex.: “Gerar post externo”, “Gerar comunicado interno”, “Gerar briefing de campanha”.

   * Cada ferramenta chamando `build_brandcore_context()` \+ parâmetros específicos (tipo de peça, canal, objetivo).

2. **Camada de permissões**:

   * Ligar `BrandCore` \+ usuários \+ perfis (Marketing, Treinamento, Qualidade).

   * Definir quem pode editar o quê.

3. **Primeira integração com dados (vendas/atendimento)**:

   * Definir um modelo simples de “Resumo de dados” para a IA (sem mexer ainda no transacional).

Vou montar a **Ferramenta 1: “Gerar Post para Redes Sociais (Externo)”** em três camadas:

1. Fluxo de uso (tela / UX)

2. Estrutura de prompt (como falamos com o LLM)

3. Esqueleto técnico (endpoint Django \+ uso do `brand_context`)

---

## **1️⃣ Ferramenta 1 – “Gerar Post para Redes Sociais (Externo)”**

### **🔹 Objetivo da ferramenta**

Gerar um **texto de post** (e opcionalmente um **brief da imagem**) para redes sociais, **alinhado ao BrandCore FEMME**, focado em comunicação **externa**.

### **🔹 Tela / Formulário (lado do usuário)**

Campos sugeridos:

1. **Canal de publicação** (obrigatório)

   * Tipo: select

   * Opções (MVP):

     * Instagram – Feed

     * Instagram – Carrossel

     * Instagram – Stories

     * LinkedIn – Feed

     * Facebook – Feed

2. **Tipo de post** (obrigatório)

   * Ex.:

     * Informativo (educação em saúde)

     * Institucional (marca / FEMME)

     * Campanha específica

     * Convite para exame / agendamento

3. **Tema principal** (obrigatório)

   * Texto curto

   * Ex.: “Prevenção de câncer de colo do útero”, “Importância do check-up anual”, etc.

4. **Segmento de público** (obrigatório)

   * Select alimentado pela tabela `SegmentoPublico` do BrandCore

   * Ex.: Gestantes, Mulheres 25–45, Colaboradoras, Médicas parceiras…

5. **Objetivo do post** (obrigatório)

   * Ex.:

     * Gerar conscientização

     * Incentivar agendamento

     * Explicar um exame

     * Reforçar autoridade da marca

6. **Tom de emoção desejado (dentro do tom FEMME)** (opcional)

   * Ex.: mais inspirador, mais educativo, mais acolhedor, mais objetivo

7. **Incluir referência de campanha ativa?** (opcional)

   * Checkbox \+ select de campanha (no futuro, quando módulo Campanhas estiver pronto)

8. **Instruções adicionais** (opcional)

   * Campo de texto: “Evitar falar de…” / “Conectar com Outubro Rosa” etc.

9. **Saída desejada**

   * Texto do post

   * Sugestão de legenda curta (se for carrossel)

   * Sugestão de estrutura do carrossel (se tipo \= carrossel)

   * Brief para a imagem (para usar depois em geração de imagem)

👉 Tudo isso \+ `brand_context` \= prompt perfeito.

---

## **2️⃣ Estrutura do prompt para o LLM**

A ideia é **sempre**:

* `system`: regras fixas (sobre FEMME, papel do modelo, cuidados de comunicação).

* `assistant (contexto)`: brand\_context \+ info de canal/segmento transformado em resumo.

* `user`: pedido específico do usuário.

### **2.1. Exemplo de montagem de prompt (conceito)**

`brand_context = build_brandcore_context(brand_core)  # já fizemos esse serviço`

`mensagem_system = """`  
`Você é um assistente de marketing do FEMME, focado em saúde da mulher.`  
`Sua função é criar textos para redes sociais alinhados ao tom de voz, público-alvo e identidade da marca.`

`Cuidados importantes:`  
`- Não faça promessas de cura ou resultado de exame.`  
`- Não dê diagnósticos nem recomendações clínicas individualizadas.`  
`- Seja sempre responsável, acolhedor e tecnicamente correto.`  
`- Use linguagem acessível, respeitosa e alinhada às diretrizes do FEMME.`

`Sempre responda em português do Brasil.`  
`"""`

`mensagem_contexto = f"""`  
`Abaixo estão as informações estruturadas da marca FEMME:`

`[BRAND_CORE]`  
`{json.dumps(brand_context, ensure_ascii=False, indent=2)}`

`Agora, considere também as especificações do conteúdo a ser gerado:`

`- Canal: {canal}`  
`- Tipo de post: {tipo_post}`  
`- Tema: {tema}`  
`- Segmento de público: {segmento.nome_segmento}`  
`- Objetivo do post: {objetivo_post}`  
`- Emoção desejada: {emocao_desejada or "padrão da marca"}`  
`- Instruções adicionais: {instrucoes_adicionais or "nenhuma"}`

`Use esse contexto para criar um conteúdo alinhado à marca.`  
`"""`

`mensagem_user = """`  
`Gere o conteúdo do post com os seguintes elementos:`

`1. Texto principal do post, pronto para publicação no canal especificado.`  
`2. Uma sugestão de CTA adequado ao objetivo.`  
`3. Se o canal for de imagem (ex.: Instagram feed), descreva também um BRIEF VISUAL para a peça, alinhado à identidade visual.`  
`4. Se o tipo de post for 'carrossel', sugira a divisão em 3 a 5 slides, com título e foco para cada slide.`

`Devolva a resposta em JSON com a seguinte estrutura:`

`{`  
  `"texto_post": "...",`  
  `"cta": "...",`  
  `"brief_visual": "...",`  
  `"estrutura_carrossel": [`  
    `{"slide": 1, "titulo": "...", "descricao": "..."}`  
  `]`  
`}`  
`"""`

Esse formato já entrega algo **direto pro front** (sem ter que parsear texto solto).

---

## **3️⃣ Esqueleto técnico – endpoint Django**

### **3.1. Serializer (entrada do usuário)**

`# serializers.py`  
`from rest_framework import serializers`

`class SocialPostRequestSerializer(serializers.Serializer):`  
    `canal = serializers.ChoiceField(choices=[`  
        `("INSTAGRAM_FEED", "Instagram - Feed"),`  
        `("INSTAGRAM_CARROSSEL", "Instagram - Carrossel"),`  
        `("INSTAGRAM_STORIES", "Instagram - Stories"),`  
        `("LINKEDIN_FEED", "LinkedIn - Feed"),`  
        `("FACEBOOK_FEED", "Facebook - Feed"),`  
    `])`  
    `tipo_post = serializers.ChoiceField(choices=[`  
        `("INFORMATIVO", "Informativo"),`  
        `("INSTITUCIONAL", "Institucional"),`  
        `("CAMPANHA", "Campanha"),`  
        `("CONVITE_EXAME", "Convite para exame/agendamento"),`  
    `])`  
    `tema = serializers.CharField()`  
    `segmento_id = serializers.IntegerField()`  
    `objetivo_post = serializers.CharField()`  
    `emocao_desejada = serializers.CharField(required=False, allow_blank=True)`  
    `instrucoes_adicionais = serializers.CharField(required=False, allow_blank=True)`

### **3.2. View (API) – versão simplificada**

`# views.py`  
`from rest_framework.views import APIView`  
`from rest_framework.response import Response`  
`from rest_framework import status`  
`from .models import BrandCore, SegmentoPublico`  
`from .serializers import SocialPostRequestSerializer`  
`from .services.brandcore_context import build_brandcore_context`  
`import json`  
`# from openai import OpenAI  # adaptar conforme client que for usar`

`class GerarPostSocialView(APIView):`  
    `def post(self, request, *args, **kwargs):`  
        `serializer = SocialPostRequestSerializer(data=request.data)`  
        `serializer.is_valid(raise_exception=True)`  
        `data = serializer.validated_data`

        `# 1. Recuperar BrandCore (no futuro: por organização/tenant, aqui presume FEMME)`  
        `brand_core = BrandCore.objects.get(nome="FEMME Global")`  
        `brand_context = build_brandcore_context(brand_core)`

        `# 2. Recuperar segmento`  
        `segmento = SegmentoPublico.objects.get(id=data["segmento_id"], brand_core=brand_core)`

        `# 3. Montar mensagens para o LLM`  
        `canal = data["canal"]`  
        `tipo_post = data["tipo_post"]`  
        `tema = data["tema"]`  
        `objetivo_post = data["objetivo_post"]`  
        `emocao = data.get("emocao_desejada") or ""`  
        `instrucoes = data.get("instrucoes_adicionais") or ""`

        `system_message = """`  
`Você é um assistente de marketing do FEMME, focado em saúde da mulher.`  
`Sua função é criar textos para redes sociais alinhados ao tom de voz, público-alvo e identidade da marca.`

`Cuidados importantes:`  
`- Não faça promessas de cura ou resultado de exame.`  
`- Não dê diagnósticos nem recomendações clínicas individualizadas.`  
`- Seja sempre responsável, acolhedor e tecnicamente correto.`  
`- Use linguagem acessível, respeitosa e alinhada às diretrizes do FEMME.`

`Sempre responda em português do Brasil.`  
        `"""`

        `context_message = f"""`  
`Abaixo estão as informações estruturadas da marca FEMME:`

`[BRAND_CORE]`  
`{json.dumps(brand_context, ensure_ascii=False)}`

`Especificações do conteúdo a ser gerado:`

`- Canal: {canal}`  
`- Tipo de post: {tipo_post}`  
`- Tema: {tema}`  
`- Segmento de público: {segmento.nome_segmento}`  
`- Objetivo do post: {objetivo_post}`  
`- Emoção desejada: {emocao or "padrão da marca"}`  
`- Instruções adicionais: {instrucoes or "nenhuma"}`  
        `"""`

        `user_message = """`  
`Gere o conteúdo do post com os seguintes elementos:`

`1. Texto principal do post, pronto para publicação no canal especificado.`  
`2. Uma sugestão de CTA adequado ao objetivo.`  
`3. Se o canal for de imagem (ex.: Instagram feed), descreva também um BRIEF VISUAL para a peça, alinhado à identidade visual.`  
`4. Se o tipo de post for 'carrossel', sugira a divisão em 3 a 5 slides, com título e foco para cada slide.`

`Devolva a resposta em JSON com a seguinte estrutura:`

`{`  
  `"texto_post": "...",`  
  `"cta": "...",`  
  `"brief_visual": "...",`  
  `"estrutura_carrossel": [`  
    `{"slide": 1, "titulo": "...", "descricao": "..."}`  
  `]`  
`}`  
        `"""`

        `# 4. Chamar o modelo (pseudo-código)`  
        `# client = OpenAI()`  
        `# completion = client.chat.completions.create(`  
        `#     model="gpt-4.1-mini",`  
        `#     messages=[`  
        `#         {"role": "system", "content": system_message},`  
        `#         {"role": "assistant", "content": context_message},`  
        `#         {"role": "user", "content": user_message},`  
        `#     ],`  
        `#     response_format={"type": "json_object"},`  
        `# )`  
        `#`  
        `# resposta_json = json.loads(completion.choices[0].message.content)`

        `# Por enquanto, vou devolver um stub simbólico:`  
        `resposta_json = {`  
            `"texto_post": "Exemplo de texto de post alinhado ao FEMME...",`  
            `"cta": "Agende seu exame pelo nosso site ou central de atendimento.",`  
            `"brief_visual": "Foto de mulher sorrindo em ambiente de clínica, tons claros, identidade visual FEMME.",`  
            `"estrutura_carrossel": [],`  
        `}`

        `return Response(resposta_json, status=status.HTTP_200_OK)`

Agora a ideia é: **tudo que a IA gerar vira um “registro” com status**, histórico e dono.  
 Vou focar em:

1. Modelo de dados do conteúdo gerado

2. Workflow (transições de status)

3. Esqueleto em Django

4. Como isso encaixa na ferramenta que já criamos

---

## **1️⃣ Modelo de dados – conteúdo gerado \+ histórico**

Vou chamar de **GeneratedContent** (já pensando em futuros tipos: post, e-mail, apresentação, etc.).

### **📦 Tabela principal: `GeneratedContent`**

Campos chave:

* `id`

* `brand_core` → FK para **BrandCore** (ex.: FEMME Global)

* `tool_type` → qual ferramenta gerou

  * Ex.: `"SOCIAL_POST"`, `"EMAIL_INTERNO"`, `"RELATORIO"`, etc.

* **Parâmetros da solicitação** (o que o usuário pediu):

  * `canal` (INSTAGRAM\_FEED, LINKEDIN\_FEED…)

  * `tipo_post`

  * `tema`

  * `segmento` → FK `SegmentoPublico`

  * `objetivo_post`

  * `emocao_desejada`

  * `instrucoes_adicionais`

* **Snapshot de contexto**:

  * `brand_context_snapshot` → JSONField  
     (BrandCore no momento da geração)

  * `model_input` → JSONField  
     (prompt “estruturado” enviado à IA, se quiser guardar)

* **Resultado gerado pela IA**:

  * `model_output` → JSONField  
     (texto\_post, cta, brief\_visual, estrutura\_carrossel…)

* **Status / workflow**:

  * `status` → enum:

    * `DRAFT`

    * `IN_REVIEW`

    * `APPROVED`

    * `REJECTED`

* **Quem fez o quê**:

  * `created_by` → FK User

  * `last_modified_by` → FK User (nullable)

  * `current_reviewer` → FK User (nullable, opcional)

* **Outros**:

  * `titulo_interno` (opcional – ex.: “Post Outubro Rosa – Gestantes”)

  * `canal_label` (para mostrar “Instagram Feed” bonitinho no front)

  * `created_at`, `updated_at`

---

### **📜 Histórico / Log: `ApprovalEvent` (ou `WorkflowLog`)**

Essa tabela guarda **tudo que aconteceu** com aquele conteúdo:

* `id`

* `generated_content` → FK `GeneratedContent`

* `action` → enum:

  * `CREATED`

  * `SENT_TO_REVIEW`

  * `APPROVED`

  * `REJECTED`

  * `EDITED`

* `performed_by` → FK User

* `comment` → texto opcional (motivo da reprovação, observação etc.)

* `created_at`

Isso te permite:

* Ver o “caminho” do conteúdo

* Saber quem aprovou / reprovou

* Auditar depois (“por que esse texto saiu assim?”)

---

## **2️⃣ Workflow – como o status muda**

Fluxo simples para começar (e muito prático):

1. **Usuário gera o conteúdo** (Ferramenta Social Post)

   * Cria `GeneratedContent` com:

     * `status = "DRAFT"`

     * `created_by = usuário`

   * Cria `ApprovalEvent` com `action="CREATED"`

2. **Usuário revisa e clica “Enviar para revisão”**

   * Atualiza:

     * `status = "IN_REVIEW"`

     * `current_reviewer` (opcional, ou deixa nulo)

   * Cria `ApprovalEvent` com `action="SENT_TO_REVIEW"`

3. **Revisor (Marketing / Qualidade) abre fila “Em revisão”**

   * Vê lista de `GeneratedContent` com `status="IN_REVIEW"`

   * Pode:

     * **Aprovar**

       * `status = "APPROVED"`

       * Cria `ApprovalEvent` com `action="APPROVED"`

     * **Reprovar** (com comentário)

       * `status = "REJECTED"`

       * Cria `ApprovalEvent` com `action="REJECTED"` \+ `comment`

4. **Usuário pode editar e reenviar**

   * Edição manual do texto → `EDITED`

   * Se reenviar:

     * `status = "IN_REVIEW"`

     * Novo `ApprovalEvent` com `SENT_TO_REVIEW`

Isso já resolve o MVP de governança sem virar um inferno de complexidade.

---

## **3️⃣ Esqueleto em Django**

### **3.1. Model `GeneratedContent`**

`from django.db import models`  
`from django.conf import settings`  
`from .models import BrandCore, SegmentoPublico  # ajusta import conforme estrutura`  
`from django.contrib.postgres.fields import JSONField  # ou models.JSONField (Django 3.1+)`

`class GeneratedContent(models.Model):`  
    `STATUS_CHOICES = [`  
        `("DRAFT", "Rascunho"),`  
        `("IN_REVIEW", "Em revisão"),`  
        `("APPROVED", "Aprovado"),`  
        `("REJECTED", "Reprovado"),`  
    `]`

    `TOOL_TYPE_CHOICES = [`  
        `("SOCIAL_POST", "Post para redes sociais"),`  
        `# futuro: ("INTERNAL_EMAIL", "E-mail interno"), etc.`  
    `]`

    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="conteudos_gerados")`  
    `tool_type = models.CharField(max_length=50, choices=TOOL_TYPE_CHOICES, default="SOCIAL_POST")`

    `# parâmetros de geração (para rastreio)`  
    `canal = models.CharField(max_length=50)`  
    `tipo_post = models.CharField(max_length=50)`  
    `tema = models.CharField(max_length=255)`  
    `segmento = models.ForeignKey(SegmentoPublico, on_delete=models.PROTECT, related_name="conteudos_gerados")`  
    `objetivo_post = models.CharField(max_length=255)`  
    `emocao_desejada = models.CharField(max_length=100, blank=True)`  
    `instrucoes_adicionais = models.TextField(blank=True)`

    `# snapshots e resultado`  
    `brand_context_snapshot = models.JSONField(blank=True, null=True)`  
    `model_input = models.JSONField(blank=True, null=True)`  
    `model_output = models.JSONField(blank=True, null=True)`

    `status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="DRAFT")`

    `titulo_interno = models.CharField(max_length=255, blank=True)`  
    `canal_label = models.CharField(max_length=100, blank=True)`

    `created_by = models.ForeignKey(`  
        `settings.AUTH_USER_MODEL,`  
        `on_delete=models.SET_NULL,`  
        `related_name="conteudos_criados",`  
        `null=True,`  
        `blank=True,`  
    `)`  
    `last_modified_by = models.ForeignKey(`  
        `settings.AUTH_USER_MODEL,`  
        `on_delete=models.SET_NULL,`  
        `related_name="conteudos_modificados",`  
        `null=True,`  
        `blank=True,`  
    `)`  
    `current_reviewer = models.ForeignKey(`  
        `settings.AUTH_USER_MODEL,`  
        `on_delete=models.SET_NULL,`  
        `related_name="conteudos_em_revisao",`  
        `null=True,`  
        `blank=True,`  
    `)`

    `created_at = models.DateTimeField(auto_now_add=True)`  
    `updated_at = models.DateTimeField(auto_now=True)`

    `def __str__(self):`  
        `return self.titulo_interno or f"{self.get_tool_type_display()} – {self.id}"`

### **3.2. Model `ApprovalEvent` / `WorkflowLog`**

`class ApprovalEvent(models.Model):`  
    `ACTION_CHOICES = [`  
        `("CREATED", "Criado"),`  
        `("SENT_TO_REVIEW", "Enviado para revisão"),`  
        `("APPROVED", "Aprovado"),`  
        `("REJECTED", "Reprovado"),`  
        `("EDITED", "Editado"),`  
    `]`

    `generated_content = models.ForeignKey(`  
        `GeneratedContent,`  
        `on_delete=models.CASCADE,`  
        `related_name="workflow_events",`  
    `)`  
    `action = models.CharField(max_length=20, choices=ACTION_CHOICES)`  
    `performed_by = models.ForeignKey(`  
        `settings.AUTH_USER_MODEL,`  
        `on_delete=models.SET_NULL,`  
        `null=True,`  
        `blank=True,`  
        `related_name="workflow_actions",`  
    `)`  
    `comment = models.TextField(blank=True)`  
    `created_at = models.DateTimeField(auto_now_add=True)`

    `class Meta:`  
        `ordering = ["created_at"]`

    `def __str__(self):`  
        `return f"{self.generated_content_id} – {self.action} – {self.created_at:%d/%m/%Y %H:%M}"`

---

## **4️⃣ Como encaixa na ferramenta “Gerar Post Social”**

Naquele `GerarPostSocialView`, depois de receber a resposta da IA, em vez de só devolver JSON, você:

1. Salva `GeneratedContent`

2. Loga o evento `CREATED`

3. Devolve para o front:

   * os dados gerados

   * o `id` do conteúdo salvo

   * o `status` atual (`DRAFT`)

### **Exemplo (meio pseudo-código):**

`from .models import GeneratedContent, ApprovalEvent`

`# ... dentro da view, depois de resposta da IA:`

`generated = GeneratedContent.objects.create(`  
    `brand_core=brand_core,`  
    `tool_type="SOCIAL_POST",`  
    `canal=canal,`  
    `tipo_post=tipo_post,`  
    `tema=tema,`  
    `segmento=segmento,`  
    `objetivo_post=objetivo_post,`  
    `emocao_desejada=emocao,`  
    `instrucoes_adicionais=instrucoes,`  
    `brand_context_snapshot=brand_context,`  
    `model_input={  # opcional`  
        `"system": system_message,`  
        `"context": context_message,`  
        `"user": user_message,`  
    `},`  
    `model_output=resposta_json,`  
    `status="DRAFT",`  
    `created_by=request.user if request.user.is_authenticated else None,`  
`)`

`ApprovalEvent.objects.create(`  
    `generated_content=generated,`  
    `action="CREATED",`  
    `performed_by=request.user if request.user.is_authenticated else None,`  
`)`

`return Response(`  
    `{`  
        `"id": generated.id,`  
        `"status": generated.status,`  
        `"conteudo": resposta_json,`  
    `},`  
    `status=status.HTTP_200_OK,`  
`)`

Depois você terá endpoints tipo:

* `POST /conteudos/{id}/enviar-para-revisao`

* `POST /conteudos/{id}/aprovar`

* `POST /conteudos/{id}/reprovar`

* `GET /conteudos?status=IN_REVIEW`

* etc.

Boa, vamos colocar **dados reais** entrando no jogo 🔍📊

Vou fazer em 3 partes:

1. Modelo de dados para **Bloco de Dados & Insights (MVP)**

2. Exemplo de **JSON de contexto** que vai para o LLM

3. Como integrar isso ao que já temos (`build_brandcore_context` \+ n8n / DB externo)

---

## **1️⃣ Modelo de dados: BusinessSnapshot (MVP)**

A ideia: você **não vai espelhar o banco transacional** aqui.  
 Vai guardar **resumos prontos pra consumo humano \+ IA**.

### **Entidade principal: `BusinessSnapshot`**

* Relacionado a um `BrandCore` (FEMME Global)

* Referente a um período (mensal, trimestral, etc.)

* Guarda listas como JSON (sem over-normalizar no MVP)

`# models.py`

`class BusinessSnapshot(models.Model):`  
    `PERIOD_TYPE_CHOICES = [`  
        `("MENSAL", "Mensal"),`  
        `("TRIMESTRAL", "Trimestral"),`  
        `("ANUAL", "Anual"),`  
        `("CUSTOM", "Customizado"),`  
    `]`

    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="business_snapshots")`  
    `period_type = models.CharField(max_length=20, choices=PERIOD_TYPE_CHOICES, default="MENSAL")`  
    `period_label = models.CharField(`  
        `max_length=100,`  
        `help_text="Ex.: 'Jan/2026', '1º trimestre 2026', 'Últimos 90 dias'",`  
    `)`

    `# Dados agregados (MVP em JSON)`  
    `top_exams_by_volume = models.JSONField(blank=True, null=True)`  
    `exams_in_growth = models.JSONField(blank=True, null=True)`  
    `exams_in_decline = models.JSONField(blank=True, null=True)`  
    `top_units_by_growth = models.JSONField(blank=True, null=True)`  
    `top_reasons_for_contact = models.JSONField(blank=True, null=True)`

    `# Observações humanas ou geradas pela IA`  
    `strategic_notes = models.TextField(`  
        `blank=True,`  
        `help_text="Resumo estratégico escrito por humano ou IA (pode ser editado).",`  
    `)`

    `# Controle`  
    `is_active = models.BooleanField(default=True)  # snapshot "atual" para uso no contexto`  
    `created_at = models.DateTimeField(auto_now_add=True)`  
    `updated_at = models.DateTimeField(auto_now=True)`

    `class Meta:`  
        `ordering = ["-created_at"]`

    `def __str__(self):`  
        `return f"{self.brand_core.nome} – {self.period_label}"`

### **Estrutura sugerida dos JSONs (campo por campo)**

Isso aqui é **só convenção**, mas ajuda:

#### **`top_exams_by_volume`**

`[`  
  `{"name": "Papanicolau", "code": "PAP01", "volume": 12500, "variation_vs_prev": 0.12},`  
  `{"name": "Mamografia", "code": "MAMO", "volume": 9800, "variation_vs_prev": 0.08}`  
`]`

#### **`exams_in_growth` / `exams_in_decline`**

Mesmo esquema, mas pode ser só top 5\.

#### **`top_units_by_growth`**

`[`  
  `{"unit_name": "Unidade Paulista", "city": "São Paulo", "growth_rate": 0.18},`  
  `{"unit_name": "Unidade Santo André", "city": "Santo André", "growth_rate": 0.11}`  
`]`

#### **`top_reasons_for_contact`**

`[`  
  `{"reason": "Dúvidas sobre preparo de exame", "percentage": 0.32},`  
  `{"reason": "Entrega de resultados", "percentage": 0.21},`  
  `{"reason": "Agendamento", "percentage": 0.19}`  
`]`

---

## **2️⃣ Como isso entra no contexto da IA**

A ideia: quando você for gerar um post, relatório, insight etc., você pega:

* `brand_context` (já fazemos hoje)

* **\+ um snapshot ativo de `BusinessSnapshot`**

### **2.1. Função para montar o “business\_context”**

`# services/business_context.py`

`from .models import BusinessSnapshot, BrandCore`

`def build_business_context(brand_core: BrandCore) -> dict | None:`  
    `snapshot = (`  
        `brand_core.business_snapshots`  
        `.filter(is_active=True)`  
        `.order_by("-created_at")`  
        `.first()`  
    `)`  
    `if not snapshot:`  
        `return None`

    `return {`  
        `"period_type": snapshot.period_type,`  
        `"period_label": snapshot.period_label,`  
        `"top_exams_by_volume": snapshot.top_exams_by_volume or [],`  
        `"exams_in_growth": snapshot.exams_in_growth or [],`  
        `"exams_in_decline": snapshot.exams_in_decline or [],`  
        `"top_units_by_growth": snapshot.top_units_by_growth or [],`  
        `"top_reasons_for_contact": snapshot.top_reasons_for_contact or [],`  
        `"strategic_notes": snapshot.strategic_notes or "",`  
    `}`

### **2.2. Como encaixar no `build_brandcore_context`**

Você pode simplesmente **adicionar um bloco novo**:

`# services/brandcore_context.py`

`from .business_context import build_business_context`

`def build_brandcore_context(brand_core: BrandCore) -> dict:`  
    `# ... tudo que já fizemos antes ...`  
    `context = {`  
        `"brand": {...},`  
        `"audience_segments": [...],`  
        `"tone_of_voice": {...},`  
        `"visual_identity": {...},`  
    `}`

    `business_context = build_business_context(brand_core)`  
    `if business_context:`  
        `context["business_insights"] = business_context`

    `return context`

Agora, qualquer ferramenta que chamar `build_brandcore_context()` passa a ter também:

`"business_insights": {`  
  `"period_type": "MENSAL",`  
  `"period_label": "Out/2025",`  
  `"top_exams_by_volume": [...],`  
  `"exams_in_growth": [...],`  
  `"exams_in_decline": [...],`  
  `"top_units_by_growth": [...],`  
  `"top_reasons_for_contact": [...],`  
  `"strategic_notes": "Crescimento importante em preventivo nas unidades X e Y..."`  
`}`

---

## **3️⃣ Usando isso no prompt do LLM (exemplo simples)**

Voltando ao exemplo da ferramenta de post:

`brand_context = build_brandcore_context(brand_core)`

`context_message = f"""`  
`Abaixo estão as informações estruturadas da marca FEMME:`

`[BRAND_CORE]`  
`{json.dumps(brand_context, ensure_ascii=False)}`

`Seção de dados de negócio (business_insights), se presente, pode ser usada para enriquecer o conteúdo com contexto estratégico.`   
`Não invente números. Se usar números, use apenas os que estiverem no campo 'business_insights'.`  
`"""`

E se você quiser ser mais específico em casos de relatório/insight, dá pra direcionar assim:

“Use apenas os dados presentes em `business_insights`.  
 Se algo não estiver nesse bloco, não invente – apenas diga que a informação não está disponível.”

Isso ajuda a **reduzir alucinação em números**.

---

## **4️⃣ De onde vem esse BusinessSnapshot? (integrações)**

### **Cenário MVP mais realista:**

1. **n8n puxa dados do banco interno / Salesforce**

   * Jobs agendados (ex.: 1 vez por dia ou por mês)

   * Faz queries SQL ou chama APIs

   * Consolida os dados (agregações) no próprio n8n

2. **n8n chama uma API da sua aplicação Django**

   * Endpoint do tipo: `POST /api/business-snapshots/sync/`

   * Enviando um JSON já nesse formato:

`{`  
  `"brand_core_id": 1,`  
  `"period_type": "MENSAL",`  
  `"period_label": "Nov/2025",`  
  `"top_exams_by_volume": [...],`  
  `"exams_in_growth": [...],`  
  `"exams_in_decline": [...],`  
  `"top_units_by_growth": [...],`  
  `"top_reasons_for_contact": [...],`  
  `"strategic_notes": "..."`  
`}`

3.   
4. **Django recebe isso e cria/atualiza o snapshot**

Assim, sua aplicação não precisa conhecer detalhes do banco operacional do FEMME: ela só consome os **resumos já organizados**.

Se quiser, pode ter uma lógica simples no endpoint:

* desativar snapshots antigos (`is_active=False`) quando novo período chega

* manter histórico todo para comparações futuras

---

## **5️⃣ Onde isso começa a ser usado de verdade?**

Logo de cara, você pode usar `business_insights` em:

* **Posts externos com foco em “crescimento de exame X”**

   ex.: “crescimento de exames preventivos”, “procura por mamografia aumentou X%”

* **Relatórios gerados pela IA** (ferramenta futura):

  * “Resuma o desempenho do último período para o marketing FEMME”

  * “Quais oportunidades de campanha você enxerga com base nos dados?”

* **Materiais internos**:

  * Comunicados internos para colaboradores:  
     “crescimento de demanda em tais exames”, “unidades em destaque” etc.

Perfeito, vamos dar vida à **Ferramenta 2: Insight / Relatório de Desempenho** usando o que já montamos de `business_insights` 💡📊

Vou seguir a mesma lógica da Ferramenta 1:

1. Tela / fluxo de uso

2. Estrutura de prompt

3. Endpoint Django reutilizando `GeneratedContent`

4. Como isso se conecta com snapshots e workflow

---

## **1️⃣ Ferramenta 2 – “Gerar Insight / Relatório de Desempenho”**

### **Objetivo**

Gerar um **texto estruturado** para uso do marketing / diretoria, a partir do `BusinessSnapshot` ativo:

* Pode ser:

  * Resumo geral do período

  * Insight de oportunidades de campanha

  * Comunicação interna para colaboradores

### **Tela / Formulário (lado do usuário)**

Campos sugeridos:

1. **Tipo de saída desejada** (obrigatório)

   * `RESUMO_GERAL` – relatório conciso do período

   * `OPORTUNIDADES_MARKETING` – foco em ideias de campanha

   * `COMUNICADO_INTERNO` – texto para mandar a colaboradores

   * (no futuro: `APRESENTACAO_SLIDES`, `EMAIL_DIRETORIA` etc.)

2. **Período de referência** (obrigatório, mas simples)

   * Select populado a partir dos `BusinessSnapshot`:

     * “Nov/2025 (Mensal)”

     * “4º trimestre 2025”

   * MVP: você pode usar sempre o `is_active=True`, mas já deixar a UI pronta pra vários.

3. **Foco principal** (opcional)

   * Texto curto:  
      Ex.: “exames preventivos”, “mamografia”, “gestantes”, “unidades X e Y”

4. **Nível de detalhe** (opcional)

   * `RESUMIDO` (até 2–3 parágrafos)

   * `DETALHADO` (mais explicativo, com tópicos)

5. **Tom da peça** (opcional)

   * `INSTITUCIONAL` (para diretoria / stakeholders)

   * `MOTIVACIONAL_INTERNO` (para colaboradores)

   * `ANALITICO` (mais técnico)

6. **Instruções adicionais** (opcional)

   * Ex.: “Incluir uma chamada final propondo reunião de planejamento.”

Saída esperada:

* Texto estruturado em seções, por exemplo:

  * Contexto geral

  * Pontos positivos

  * Pontos de atenção

  * Oportunidades

  * Sugestão de próximos passos

---

## **2️⃣ Prompt para o LLM usando `business_insights`**

Aqui a estrela é o bloco `business_insights` dentro do `brand_context`.

### **Montagem conceitual**

`brand_context = build_brandcore_context(brand_core)`  
`business_context = brand_context.get("business_insights")  # só por legibilidade`

`system_message = """`  
`Você é um assistente de marketing e planejamento do FEMME, focado em transformar dados de desempenho`  
`em análises claras, responsáveis e acionáveis.`

`Cuidados importantes:`  
`- Use apenas os dados fornecidos em 'business_insights'. Não invente números.`  
`- Se não houver dado suficiente sobre algo, apenas diga isso de forma clara.`  
`- Mantenha o tom alinhado ao FEMME: responsável, humano, técnico sem ser frio.`  
`Sempre responda em português do Brasil.`  
`"""`

`context_message = f"""`  
`Abaixo estão as informações estruturadas da marca FEMME, incluindo o bloco de dados de negócio:`

`[BRAND_CORE + BUSINESS_INSIGHTS]`  
`{json.dumps(brand_context, ensure_ascii=False)}`

`Lembre-se:`  
`- Qualquer número citado deve existir em 'business_insights'.`  
`- Se algum valor estiver ausente, não invente: descreva qualitativamente.`  
`"""`

`user_message = f"""`  
`Gere um texto com base nas especificações:`

`- Tipo de saída: {tipo_saida}  (por ex.: RESUMO_GERAL, OPORTUNIDADES_MARKETING, COMUNICADO_INTERNO)`  
`- Período de referência: {snapshot.period_label}`  
`- Foco principal: {foco_principal or "nenhum foco específico"}`  
`- Nível de detalhe: {nivel_detalhe or "PADRÃO"}`  
`- Tom da peça: {tom_peca or "INSTITUCIONAL"}`  
`- Instruções adicionais: {instrucoes_adicionais or "nenhuma"}`

`Regras de formatação:`

`- Estruture o texto em seções, por exemplo:`  
  `- 'Contexto do período'`  
  `- 'Principais destaques'`  
  `- 'Pontos de atenção'`  
  `- 'Oportunidades e recomendações'`

`- Se o tipo de saída for 'COMUNICADO_INTERNO':`  
  `- Use uma linguagem mais próxima e motivacional, mas ainda profissional.`  
  `- Evite jargões técnicos excessivos.`

`- Se o tipo de saída for 'OPORTUNIDADES_MARKETING':`  
  `- Foque nas oportunidades de campanha ou comunicação, com base nas tendências observadas nos exames, unidades ou motivos de contato.`

`Retorne a resposta em JSON no formato:`

`{`  
  `"titulo": "...",`  
  `"subtitulo": "...",`  
  `"blocos": [`  
    `{`  
      `"titulo_bloco": "Contexto do período",`  
      `"conteudo": "..."`  
    `},`  
    `{`  
      `"titulo_bloco": "Principais destaques",`  
      `"conteudo": "..."`  
    `},`  
    `{`  
      `"titulo_bloco": "Pontos de atenção",`  
      `"conteudo": "..."`  
    `},`  
    `{`  
      `"titulo_bloco": "Oportunidades e próximos passos",`  
      `"conteudo": "..."`  
    `}`  
  `]`  
`}`  
`"""`

---

## **3️⃣ Endpoint Django – “Gerar Insight de Desempenho”**

Vamos usar o mesmo `GeneratedContent`, só mudando o `tool_type` e o conteúdo dentro de `model_output`.

### **3.1. Serializer de entrada**

`# serializers.py`  
`from rest_framework import serializers`

`class BusinessInsightRequestSerializer(serializers.Serializer):`  
    `snapshot_id = serializers.IntegerField(required=False)  # se vazio, usar ativo`  
    `tipo_saida = serializers.ChoiceField(choices=[`  
        `("RESUMO_GERAL", "Resumo geral do período"),`  
        `("OPORTUNIDADES_MARKETING", "Oportunidades de marketing"),`  
        `("COMUNICADO_INTERNO", "Comunicado interno"),`  
    `])`  
    `foco_principal = serializers.CharField(required=False, allow_blank=True)`  
    `nivel_detalhe = serializers.ChoiceField(`  
        `choices=[("RESUMIDO", "Resumido"), ("DETALHADO", "Detalhado")],`  
        `required=False`  
    `)`  
    `tom_peca = serializers.ChoiceField(`  
        `choices=[`  
            `("INSTITUCIONAL", "Institucional"),`  
            `("MOTIVACIONAL_INTERNO", "Motivacional interno"),`  
            `("ANALITICO", "Analítico"),`  
        `],`  
        `required=False`  
    `)`  
    `instrucoes_adicionais = serializers.CharField(required=False, allow_blank=True)`

### **3.2. View – gerando o insight \+ salvando como `GeneratedContent`**

`# views.py`  
`from rest_framework.views import APIView`  
`from rest_framework.response import Response`  
`from rest_framework import status`  
`from .models import BrandCore, BusinessSnapshot, GeneratedContent, ApprovalEvent`  
`from .serializers import BusinessInsightRequestSerializer`  
`from .services.brandcore_context import build_brandcore_context`  
`import json`

`class GerarInsightDesempenhoView(APIView):`  
    `def post(self, request, *args, **kwargs):`  
        `serializer = BusinessInsightRequestSerializer(data=request.data)`  
        `serializer.is_valid(raise_exception=True)`  
        `data = serializer.validated_data`

        `brand_core = BrandCore.objects.get(nome="FEMME Global")`

        `# snapshot: se o usuário não escolher, pega o ativo`  
        `snapshot_id = data.get("snapshot_id")`  
        `if snapshot_id:`  
            `snapshot = BusinessSnapshot.objects.get(id=snapshot_id, brand_core=brand_core)`  
        `else:`  
            `snapshot = (`  
                `brand_core.business_snapshots`  
                `.filter(is_active=True)`  
                `.order_by("-created_at")`  
                `.first()`  
            `)`

        `if not snapshot:`  
            `return Response(`  
                `{"detail": "Nenhum snapshot de dados encontrado para o FEMME."},`  
                `status=status.HTTP_400_BAD_REQUEST,`  
            `)`

        `brand_context = build_brandcore_context(brand_core)`

        `tipo_saida = data["tipo_saida"]`  
        `foco_principal = data.get("foco_principal") or ""`  
        `nivel_detalhe = data.get("nivel_detalhe") or "RESUMIDO"`  
        `tom_peca = data.get("tom_peca") or "INSTITUCIONAL"`  
        `instrucoes = data.get("instrucoes_adicionais") or ""`

        `system_message = """(como definido acima...)"""`  
        `context_message = f"""`  
`Abaixo estão as informações estruturadas da marca FEMME, incluindo o bloco de dados de negócio:`

`[BRAND_CORE + BUSINESS_INSIGHTS]`  
`{json.dumps(brand_context, ensure_ascii=False)}`  
`"""`  
        `user_message = f"""(aquele blocão com as instruções e JSON desejado...)"""`

        `# Chamada ao LLM (pseudo)`  
        `# completion = client.chat.completions.create(...)`  
        `# resposta_json = json.loads(completion.choices[0].message.content)`

        `resposta_json = {`  
            `"titulo": "Resumo de desempenho – Exemplo",`  
            `"subtitulo": f"Período: {snapshot.period_label}",`  
            `"blocos": [`  
                `{`  
                    `"titulo_bloco": "Contexto do período",`  
                    `"conteudo": "Resumo exemplo..."`  
                `}`  
            `]`  
        `}`

        `generated = GeneratedContent.objects.create(`  
            `brand_core=brand_core,`  
            `tool_type="BUSINESS_INSIGHT",`  
            `canal="RELATORIO",`  
            `tipo_post=tipo_saida,  # reutilizando o campo para simplificar no MVP`  
            `tema=f"Insight de desempenho {snapshot.period_label}",`  
            `segmento=None,  # pode ser opcional no modelo ou criar um segmento genérico`  
            `objetivo_post=f"Gerar {tipo_saida} para período {snapshot.period_label}",`  
            `emocao_desejada="",`  
            `instrucoes_adicionais=instrucoes,`  
            `brand_context_snapshot=brand_context,`  
            `model_input={`  
                `"system": system_message,`  
                `"context": context_message,`  
                `"user": user_message,`  
            `},`  
            `model_output=resposta_json,`  
            `status="DRAFT",`  
            `created_by=request.user if request.user.is_authenticated else None,`  
        `)`

        `ApprovalEvent.objects.create(`  
            `generated_content=generated,`  
            `action="CREATED",`  
            `performed_by=request.user if request.user.is_authenticated else None,`  
        `)`

        `return Response(`  
            `{`  
                `"id": generated.id,`  
                `"status": generated.status,`  
                `"conteudo": resposta_json,`  
            `},`  
            `status=status.HTTP_200_OK,`  
        `)`

Obs.: no futuro faz sentido ter campos específicos para insight (em vez de “canal/tipo\_post”), mas no MVP dá pra reaproveitar e depois migrar.

---

## **4️⃣ O que já temos “macro” montado até aqui**

* **Base de Conhecimento (BrandCore FEMME)**: institucional, tom, públicos, identidade visual.

* **Bloco de Dados & Insights (BusinessSnapshot)**: dados agregados prontos.

* **Função `build_brandcore_context`**: monta tudo num JSON único.

* **Ferramenta 1 – Post Social Externo**:

  * Usa BrandCore \+ Segmento \+ parâmetros.

  * Gera texto \+ brief visual.

  * Salva como `GeneratedContent` \+ workflow.

* **Ferramenta 2 – Insight/Relatório de Desempenho**:

  * Usa BrandCore \+ BusinessSnapshot.

  * Gera análise estruturada.

  * Salva como `GeneratedContent` \+ workflow.

* **Workflow de aprovação** aplicado para qualquer tipo de conteúdo gerado.

Vou desenhar um **Dashboard inicial para Marketing FEMME** já pensando em: clareza, foco no que importa e encaixe com tudo que estruturamos.

Vou dividir em:

1. Estrutura geral da tela

2. Blocos (cards) do dashboard

3. Ações rápidas (fluxos-chave)

4. Como isso conversa com permissões / outros departamentos

---

## **1️⃣ Estrutura geral da tela**

Imagina um layout tipo:

* **Topo (header)**

  1. Logo FEMME \+ nome da plataforma

  2. Nome do usuário \+ função (ex.: “Luciana – Marketing”)

  3. Atalho para “Configurações da Base FEMME”

* **Coluna lateral (menu)**

  1. Dashboard

  2. Base FEMME

  3. Ferramentas

     * Gerar post redes sociais

     * Gerar insight de desempenho

     * (outros no futuro)

  4. Conteúdos gerados

     * Meus conteúdos

     * Em revisão

     * Aprovados

  5. Dados & Relatórios

  6. Administração (se tiver permissão)

* **Área principal** dividida em seções\*\*:

  1. Visão geral da base FEMME

  2. Atalhos de geração (Ferramentas)

  3. Fila de aprovação / itens críticos

  4. Resumo de desempenho (snapshot)

---

## **2️⃣ Blocos do dashboard (versão MVP)**

### **🔹 Bloco 1 – “Saúde da Base FEMME”**

Objetivo: mostrar se a **Base de Conhecimento** está “ok para uso” ou se falta coisa.

Elementos:

* **Título:** “Base FEMME – Status”

* **Subtítulo:** “Coração da IA de Marketing”

Conteúdo:

* Badge de status:

  * 🟢 “Base preenchida e ativa”

  * 🟡 “Base parcialmente preenchida” (ex.: faltam públicos ou tom interno)

  * 🔴 “Base incompleta para uso ideal”

* Lista rápida com indicadores, tipo checklist:

  * Institucional & Posicionamento ✔️ / ⚠️

  * Públicos & Segmentos ✔️ / ⚠️

  * Tom de Voz Externo ✔️ / ⚠️

  * Tom de Voz Interno ✔️ / ⚠️

  * Identidade Visual ✔️ / ⚠️

  * Dados & Insights (BusinessSnapshot) ✔️ / ⚠️

* Botão: **“Editar Base FEMME”** → leva direto para a tela de configuração (BrandCore).

Isso ajuda o time a lembrar: “se esse bloco tá amarelo/vermelho, os conteúdos da IA vão sair piores”.

---

### **🔹 Bloco 2 – “Ferramentas Rápidas”**

Objetivo: virar o **ponto de partida do dia a dia**.

Layout tipo 3 cards:

1. **Gerar post para redes sociais**

   * Ícone de redes sociais

   * Texto curto: “Crie posts alinhados à marca FEMME com poucos cliques.”

   * Botão: **“Criar post”**

2. **Gerar insight de desempenho**

   * Ícone de gráfico / relatório

   * Texto: “Transforme dados em análises para reuniões e decisões.”

   * Botão: **“Gerar insight”**

3. **Ver conteúdos gerados**

   * Ícone de documentos

   * Texto: “Acompanhe tudo que já foi criado pela IA.”

   * Botão: **“Abrir lista”**

Esses são os fluxos mais estratégicos do MVP, então merecem posição de destaque.

---

### **🔹 Bloco 3 – “Fila de Aprovação (Marketing / Qualidade)”**

Objetivo: mostrar **governança ativa**.

Elementos:

* **Título:** “Conteúdos em revisão”

* Sub: “Itens aguardando aprovação para uso oficial”

Lista com:

* Colunas:

  * Título interno

  * Tipo (Post redes / Insight / Outro)

  * Canal (Instagram, LinkedIn, Relatório…)

  * Criado por

  * Data

  * Ações (Ver / Aprovar / Reprovar)

* No topo, um indicador:

  * “Total em revisão: 7”

  * Talvez filtro rápido: \[Todos\] \[Só posts\] \[Só insights\]

Clicar em um item leva para a **tela de revisão**:

* Mostra conteúdo gerado

* Permite editar manualmente

* Botões: **Aprovar** / **Reprovar com comentário**

---

### **🔹 Bloco 4 – “Resumo de Desempenho (Snapshot Ativo)”**

Objetivo: já “puxar” o bloco `business_insights` visualmente.

Elementos:

* **Título:** “Desempenho recente – {period\_label}”

* Exemplo: “Desempenho recente – Out/2025”

Conteúdo (resumido, sem virar dashboard BI):

* Top 3 exames por volume (nome \+ volume)

* Top 2 em crescimento / queda (sem número absurdo de detalhes)

* 1–2 frases do campo `strategic_notes`

E botões:

* **“Ver detalhes dos dados”** (tela futura de dados)

* **“Gerar insight de desempenho”** (atalho pra Ferramenta 2 já com esse snapshot selecionado)

Isso ajuda o marketing a ter contexto de negócio **sem precisar abrir outro sistema**.

---

### **🔹 Bloco 5 – “Atividade recente”**

Objetivo: consciência do que está sendo feito.

* Lista de 5–10 eventos recentes, usando `ApprovalEvent`:

  * “\[APROVADO\] Post Instagram – Outubro Rosa (por Ana – 04/12, 10h)”

  * “\[CRIADO\] Insight de desempenho – Nov/2025 (por Luciana – 03/12, 19h)”

  * “\[ENVIADO PARA REVISÃO\] Comunicado interno – Campanha Preventivo (por João…)”

Filtro simples:

* Ver “Todos”

* Ver só “Meus conteúdos”

---

## **3️⃣ Ações rápidas / Jornada do usuário**

Com esse dashboard, o fluxo de uso típico fica:

1. Usuário entra (Marketing FEMME):

   * Vê se a **Base FEMME** está ok

   * Vê se tem itens para aprovar

   * Vê um mini resumo de desempenho

2. Usuário clica em:

   * **“Criar post”** → vai pra tela da Ferramenta 1

   * **“Gerar insight”** → vai pra Ferramenta 2

   * **“Ver conteúdos em revisão”** → ajuda quem tem papel de aprovador

3. Caso perceba que algo da base está desatualizado:

   * Clica em **“Editar Base FEMME”** no Bloco 1

   * Ajusta BrandCore (tom, públicos, identidade etc.)

---

## **4️⃣ Permissões & outros departamentos**

Já dá pra encaixar **Treinamento** e **Qualidade** nesse mesmo dashboard com pequenas variações:

* **Treinamento:**

  * Vê:

    * Base FEMME (mas talvez só leitura em alguns campos)

    * Ferramentas voltadas a materiais internos (futuramente: “Gerar trilha de treinamento”, “Roteiro para vídeo interno”)

    * Conteúdos gerados marcados como `INTERNAL` ou tipo “comunicado interno”

  * Fila de aprovação pode mostrar só o que é do contexto interno.

* **Qualidade:**

  * Foco total no **Bloco de Fila de Aprovação**

  * Cards principais:

    * “Conteúdos aguardando sua revisão”

    * Logs de ações de aprovação.

Mais pra frente, você pode:

* Mostrar cards diferentes por perfil (admin, marketing, treinamento, qualidade).

* Ou usar o mesmo layout, mas com filtragem de dados (ex.: “Qualidade vê só itens em revisão”).

Perfeito, então vamos de **A (endpoints/técnico do dashboard)** e depois **B (auth/permissões)** numa sequência só 👇

---

# **A) Endpoints / arquitetura técnica do Dashboard**

Vou considerar que você está usando **Django \+ Django REST Framework**.

## **1\. Estratégia geral de API pro dashboard**

Você tem duas opções:

1. **Um endpoint único** que retorna tudo o que o dashboard precisa

2. Vários endpoints menores, um por bloco

Eu recomendo:

* **Para o front (SPA / página inicial)**: **1 endpoint agregado**

* Internamente, você pode ter **funções de serviço por bloco**, para organizar regra de negócio.

Sugestão:

* `GET /api/dashboard/summary/` → retorna:

  * base\_status

  * tools (atalhos)

  * approvals\_queue

  * business\_snapshot

  * recent\_activity

---

## **2\. Estrutura de resposta JSON (exemplo)**

Algo assim:

`{`  
  `"base_status": {`  
    `"ok": true,`  
    `"level": "YELLOW",`  
    `"message": "Base parcialmente preenchida: faltam públicos e tom interno.",`  
    `"checks": {`  
      `"institucional": true,`  
      `"publicos_segmentos": false,`  
      `"tom_externo": true,`  
      `"tom_interno": false,`  
      `"identidade_visual": true,`  
      `"business_insights": true`  
    `}`  
  `},`  
  `"tools": [`  
    `{`  
      `"id": "SOCIAL_POST",`  
      `"label": "Gerar post para redes sociais",`  
      `"description": "Crie posts alinhados à marca FEMME com poucos cliques.",`  
      `"primary_action": "/app/ferramentas/social-post"`  
    `},`  
    `{`  
      `"id": "BUSINESS_INSIGHT",`  
      `"label": "Gerar insight de desempenho",`  
      `"description": "Transforme dados em análises para reuniões e decisões.",`  
      `"primary_action": "/app/ferramentas/insight-desempenho"`  
    `}`  
  `],`  
  `"approvals_queue": {`  
    `"total": 5,`  
    `"items": [`  
      `{`  
        `"id": 123,`  
        `"titulo_interno": "Post Outubro Rosa – Gestantes",`  
        `"tool_type": "SOCIAL_POST",`  
        `"tool_type_label": "Post para redes sociais",`  
        `"canal_label": "Instagram – Feed",`  
        `"status": "IN_REVIEW",`  
        `"created_by": "Ana Souza",`  
        `"created_at": "2025-12-03T18:20:00Z"`  
      `}`  
    `]`  
  `},`  
  `"business_snapshot": {`  
    `"exists": true,`  
    `"period_label": "Nov/2025",`  
    `"top_exams_by_volume": [`  
      `{"name": "Papanicolau", "volume": 12500},`  
      `{"name": "Mamografia", "volume": 9800}`  
    `],`  
    `"highlight_notes": "Crescimento em exames preventivos e aumento de demanda na unidade Paulista."`  
  `},`  
  `"recent_activity": [`  
    `{`  
      `"id": 1,`  
      `"action": "APPROVED",`  
      `"action_label": "Aprovado",`  
      `"content_id": 120,`  
      `"content_title": "Post Outubro Rosa – Gestantes",`  
      `"performed_by": "Ana Souza",`  
      `"created_at": "2025-12-04T18:20:00Z"`  
    `}`  
  `]`  
`}`

---

## **3\. Funções de serviço por bloco (organização interna)**

### **3.1. Base status**

Regra simples: olhar se campos essenciais do `BrandCore` e relacionados estão preenchidos.

`# services/dashboard.py`

`from .models import BrandCore`

`def get_base_status(brand_core: BrandCore) -> dict:`  
    `checks = {`  
        `"institucional": bool(brand_core.descricao_resumida and brand_core.missao and brand_core.visao),`  
        `"publicos_segmentos": brand_core.segmentos.exists(),`  
        `"tom_externo": brand_core.tons_voz.filter(tipo="EXTERNO").exists(),`  
        `"tom_interno": brand_core.tons_voz.filter(tipo="INTERNO").exists(),`  
        `"identidade_visual": brand_core.identidade_visual.exists(),`  
        `"business_insights": brand_core.business_snapshots.filter(is_active=True).exists(),`  
    `}`

    `score = sum(1 for v in checks.values() if v)`  
    `if score == len(checks):`  
        `level = "GREEN"`  
        `message = "Base preenchida e ativa."`  
    `elif score >= len(checks) - 2:`  
        `level = "YELLOW"`  
        `message = "Base parcialmente preenchida: vale revisar alguns blocos."`  
    `else:`  
        `level = "RED"`  
        `message = "Base incompleta: recomenda-se completar os dados antes de usar intensivamente."`

    `return {`  
        `"ok": level in ["GREEN", "YELLOW"],`  
        `"level": level,`  
        `"message": message,`  
        `"checks": checks,`  
    `}`

---

### **3.2. Tools (atalhos)**

Aqui é estático/configurável:

`def get_tools_for_user(user) -> list[dict]:`  
    `# no futuro, pode filtrar por permissão`  
    `return [`  
        `{`  
            `"id": "SOCIAL_POST",`  
            `"label": "Gerar post para redes sociais",`  
            `"description": "Crie posts alinhados à marca FEMME com poucos cliques.",`  
            `"primary_action": "/app/ferramentas/social-post",`  
        `},`  
        `{`  
            `"id": "BUSINESS_INSIGHT",`  
            `"label": "Gerar insight de desempenho",`  
            `"description": "Transforme dados em análises para reuniões e decisões.",`  
            `"primary_action": "/app/ferramentas/insight-desempenho",`  
        `},`  
    `]`

---

### **3.3. Fila de aprovação**

Usa `GeneratedContent` filtrando por `status="IN_REVIEW"` e pelo que o usuário pode ver (auth/perms vamos tratar na parte B).

`from .models import GeneratedContent`

`def get_approvals_queue(brand_core: BrandCore, user) -> dict:`  
    `qs = GeneratedContent.objects.filter(`  
        `brand_core=brand_core,`  
        `status="IN_REVIEW",`  
    `).order_by("-created_at")[:10]`

    `items = []`  
    `for item in qs:`  
        `items.append({`  
            `"id": item.id,`  
            `"titulo_interno": item.titulo_interno or item.tema,`  
            `"tool_type": item.tool_type,`  
            `"tool_type_label": item.get_tool_type_display(),`  
            `"canal_label": item.canal_label or item.canal,`  
            `"status": item.status,`  
            `"created_by": item.created_by.get_full_name() if item.created_by else None,`  
            `"created_at": item.created_at.isoformat(),`  
        `})`

    `return {`  
        `"total": qs.count(),  # para MVP tá ok, senão faz uma query só pro count`  
        `"items": items,`  
    `}`

---

### **3.4. Business snapshot (resumo)**

`from .models import BusinessSnapshot`

`def get_dashboard_business_snapshot(brand_core: BrandCore) -> dict:`  
    `snapshot = (`  
        `brand_core.business_snapshots`  
        `.filter(is_active=True)`  
        `.order_by("-created_at")`  
        `.first()`  
    `)`

    `if not snapshot:`  
        `return {"exists": False}`

    `# pega só um resumo, não tudo`  
    `top_exams = (snapshot.top_exams_by_volume or [])[:3]`  
    `notes = snapshot.strategic_notes or ""`

    `return {`  
        `"exists": True,`  
        `"period_label": snapshot.period_label,`  
        `"top_exams_by_volume": [`  
            `{"name": e.get("name"), "volume": e.get("volume")}`  
            `for e in top_exams`  
        `],`  
        `"highlight_notes": notes,`  
    `}`

---

### **3.5. Atividade recente**

Baseado em `ApprovalEvent`.

`from .models import ApprovalEvent`

`def get_recent_activity(brand_core: BrandCore, limit: int = 10) -> list[dict]:`  
    `qs = (`  
        `ApprovalEvent.objects`  
        `.filter(generated_content__brand_core=brand_core)`  
        `.select_related("generated_content", "performed_by")`  
        `.order_by("-created_at")[:limit]`  
    `)`

    `items = []`  
    `for ev in qs:`  
        `items.append({`  
            `"id": ev.id,`  
            `"action": ev.action,`  
            `"action_label": ev.get_action_display(),`  
            `"content_id": ev.generated_content.id,`  
            `"content_title": ev.generated_content.titulo_interno or ev.generated_content.tema,`  
            `"performed_by": ev.performed_by.get_full_name() if ev.performed_by else None,`  
            `"created_at": ev.created_at.isoformat(),`  
        `})`

    `return items`

---

## **4\. View do dashboard agregando tudo**

`# views.py`  
`from rest_framework.views import APIView`  
`from rest_framework.response import Response`  
`from rest_framework import status, permissions`  
`from .models import BrandCore`  
`from .services.dashboard import (`  
    `get_base_status,`  
    `get_tools_for_user,`  
    `get_approvals_queue,`  
    `get_dashboard_business_snapshot,`  
    `get_recent_activity,`  
`)`

`class DashboardSummaryView(APIView):`  
    `permission_classes = [permissions.IsAuthenticated]`

    `def get(self, request, *args, **kwargs):`  
        `# no futuro, brand_core pode vir da org/tenant associado ao user`  
        `brand_core = BrandCore.objects.get(nome="FEMME Global")`

        `data = {`  
            `"base_status": get_base_status(brand_core),`  
            `"tools": get_tools_for_user(request.user),`  
            `"approvals_queue": get_approvals_queue(brand_core, request.user),`  
            `"business_snapshot": get_dashboard_business_snapshot(brand_core),`  
            `"recent_activity": get_recent_activity(brand_core),`  
        `}`

        `return Response(data, status=status.HTTP_200_OK)`

---

## **5\. Esqueleto HTML** 

\<\!DOCTYPE html\>  
\<html lang="pt-BR"\>  
\<head\>  
  \<meta charset="UTF-8" /\>  
  \<title\>FEMME – Painel de Marketing\</title\>  
  \<meta name="viewport" content="width=device-width, initial-scale=1.0" /\>

  \<\!-- Fonte Quicksand \--\>  
  \<link href="https://fonts.googleapis.com/css2?family=Quicksand:wght@300;400;500;600;700\&display=swap" rel="stylesheet" /\>

  \<style\>  
    :root {  
      /\* Cores principais \*/  
      \--femme-purple: \#7a3d8a;  
      \--femme-purple-soft: \#f4e9f8;  
      \--femme-green: \#00bca4;  
      \--femme-rose-soft: \#ffb7c9;

      /\* Neutras \*/  
      \--femme-white: \#ffffff;  
      \--femme-gray-light: \#f5f5f7;  
      \--femme-gray: \#77767c;  
      \--femme-gray-dark: \#34343a;

      /\* Layout \*/  
      \--radius-lg: 18px;  
      \--radius-md: 12px;  
      \--radius-sm: 8px;  
      \--shadow-soft: 0 18px 40px rgba(20, 5, 36, 0.08);  
      \--shadow-subtle: 0 10px 24px rgba(20, 5, 36, 0.05);

      \--max-width: 1280px;  
    }

    \* {  
      margin: 0;  
      padding: 0;  
      box-sizing: border-box;  
    }

    body {  
      font-family: "Quicksand", system-ui, \-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;  
      background:  
        radial-gradient(circle at top left, rgba(122, 61, 138, 0.08), transparent 55%),  
        radial-gradient(circle at bottom right, rgba(0, 188, 164, 0.06), transparent 55%);  
      color: var(--femme-gray-dark);  
      line-height: 1.5;  
    }

    img {  
      max-width: 100%;  
      display: block;  
    }

    a {  
      color: inherit;  
      text-decoration: none;  
    }

    button {  
      font-family: inherit;  
    }

    .page {  
      min-height: 100vh;  
      display: flex;  
      flex-direction: column;  
    }

    /\* HEADER \*/

    header {  
      position: sticky;  
      top: 0;  
      z-index: 20;  
      backdrop-filter: blur(16px);  
      background: rgba(255, 255, 255, 0.9);  
      border-bottom: 1px solid rgba(244, 233, 248, 0.9);  
    }

    .header-inner {  
      max-width: var(--max-width);  
      margin: 0 auto;  
      padding: 10px 20px;  
      display: flex;  
      align-items: center;  
      justify-content: space-between;  
      gap: 16px;  
    }

    .brand {  
      display: flex;  
      align-items: center;  
      gap: 10px;  
    }

    .brand-logo {  
      width: 36px;  
      height: 36px;  
      border-radius: 50%;  
      background: radial-gradient(circle at 30% 20%, \#ffb7c9 0, \#7a3d8a 45%, \#4c1f63 100%);  
      display: flex;  
      align-items: center;  
      justify-content: center;  
      color: var(--femme-white);  
      font-weight: 700;  
      font-size: 18px;  
      box-shadow: var(--shadow-subtle);  
    }

    .brand-text {  
      display: flex;  
      flex-direction: column;  
      gap: 1px;  
    }

    .brand-text .name {  
      font-weight: 700;  
      color: var(--femme-purple);  
      letter-spacing: 0.03em;  
      font-size: 15px;  
      text-transform: uppercase;  
    }

    .brand-text .tagline {  
      font-size: 11px;  
      color: var(--femme-gray);  
    }

    .header-right {  
      display: flex;  
      align-items: center;  
      gap: 14px;  
      font-size: 12px;  
    }

    .user-info {  
      display: flex;  
      align-items: center;  
      gap: 8px;  
      padding: 6px 12px;  
      border-radius: 999px;  
      background: rgba(244, 233, 248, 0.9);  
      color: var(--femme-purple);  
      font-weight: 500;  
    }

    .user-avatar {  
      width: 24px;  
      height: 24px;  
      border-radius: 999px;  
      background: linear-gradient(135deg, \#7a3d8a, \#00bca4);  
      color: \#fff;  
      display: flex;  
      align-items: center;  
      justify-content: center;  
      font-size: 12px;  
      font-weight: 600;  
    }

    .header-badge-env {  
      font-size: 11px;  
      padding: 3px 8px;  
      border-radius: 999px;  
      background: rgba(0, 188, 164, 0.08);  
      color: var(--femme-green);  
      font-weight: 600;  
      text-transform: uppercase;  
      letter-spacing: 0.05em;  
    }

    /\* LAYOUT PRINCIPAL \*/

    .shell {  
      max-width: var(--max-width);  
      margin: 0 auto;  
      padding: 18px 20px 32px;  
      flex: 1;  
      display: grid;  
      grid-template-columns: 240px minmax(0, 1fr);  
      gap: 20px;  
      align-items: flex-start;  
    }

    /\* SIDEBAR \*/

    .sidebar {  
      background: rgba(255, 255, 255, 0.9);  
      border-radius: var(--radius-lg);  
      box-shadow: var(--shadow-subtle);  
      padding: 16px 14px;  
      font-size: 13px;  
      display: flex;  
      flex-direction: column;  
      gap: 18px;  
    }

    .sidebar-section-title {  
      font-size: 11px;  
      text-transform: uppercase;  
      letter-spacing: 0.12em;  
      color: var(--femme-gray);  
      margin-bottom: 4px;  
    }

    .sidebar-nav {  
      display: flex;  
      flex-direction: column;  
      gap: 4px;  
    }

    .sidebar-link {  
      display: flex;  
      align-items: center;  
      gap: 8px;  
      padding: 7px 9px;  
      border-radius: 999px;  
      color: var(--femme-gray-dark);  
      cursor: pointer;  
      transition: background 0.15s ease, transform 0.1s ease;  
    }

    .sidebar-link span.icon {  
      width: 20px;  
      height: 20px;  
      border-radius: 999px;  
      display: inline-flex;  
      align-items: center;  
      justify-content: center;  
      font-size: 13px;  
      background: rgba(122, 61, 138, 0.04);  
      color: var(--femme-purple);  
    }

    .sidebar-link:hover {  
      background: rgba(244, 233, 248, 0.9);  
      transform: translateY(-1px);  
    }

    .sidebar-link.active {  
      background: linear-gradient(90deg, rgba(122, 61, 138, 0.12), rgba(0, 188, 164, 0.12));  
      font-weight: 600;  
      color: var(--femme-purple);  
    }

    .sidebar-divider {  
      height: 1px;  
      background: rgba(230, 224, 238, 0.85);  
      margin-block: 6px;  
    }

    /\* BOTÃO GENÉRICO \*/

    .btn {  
      display: inline-flex;  
      align-items: center;  
      justify-content: center;  
      gap: 8px;  
      border-radius: 999px;  
      padding: 8px 16px;  
      font-size: 12px;  
      font-weight: 600;  
      border: none;  
      cursor: pointer;  
      transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease, color 0.15s ease;  
      white-space: nowrap;  
    }

    .btn-primary {  
      background: var(--femme-green);  
      color: var(--femme-white);  
      box-shadow: 0 10px 22px rgba(0, 188, 164, 0.35);  
    }

    .btn-primary:hover {  
      background: \#00a08c;  
      transform: translateY(-1px);  
      box-shadow: 0 14px 26px rgba(0, 188, 164, 0.4);  
    }

    .btn-outline {  
      background: transparent;  
      color: var(--femme-purple);  
      border: 1px solid rgba(122, 61, 138, 0.45);  
    }

    .btn-outline:hover {  
      background: rgba(244, 233, 248, 0.9);  
    }

    /\* CONTEÚDO PRINCIPAL \*/

    .main {  
      display: flex;  
      flex-direction: column;  
      gap: 18px;  
    }

    /\* HERO DASHBOARD \*/

    .dash-hero {  
      background: rgba(255, 255, 255, 0.95);  
      border-radius: var(--radius-lg);  
      padding: 18px 18px 16px;  
      box-shadow: var(--shadow-soft);  
      display: grid;  
      grid-template-columns: minmax(0, 1.8fr) minmax(0, 1.2fr);  
      gap: 18px;  
      align-items: center;  
    }

    .dash-hero-left {  
      display: flex;  
      flex-direction: column;  
      gap: 8px;  
    }

    .dash-hero-kicker {  
      display: inline-flex;  
      align-items: center;  
      gap: 7px;  
      padding: 3px 10px;  
      border-radius: 999px;  
      background: rgba(244, 233, 248, 0.95);  
      color: var(--femme-purple);  
      font-size: 11px;  
      font-weight: 600;  
      letter-spacing: 0.09em;  
      text-transform: uppercase;  
    }

    .dash-hero-kicker-dot {  
      width: 7px;  
      height: 7px;  
      border-radius: 999px;  
      background: var(--femme-green);  
      box-shadow: 0 0 0 4px rgba(0, 188, 164, 0.25);  
    }

    .dash-hero-title {  
      font-size: 22px;  
      color: var(--femme-purple);  
    }

    .dash-hero-title span.highlight {  
      background: linear-gradient(120deg, \#7a3d8a, \#00bca4);  
      \-webkit-background-clip: text;  
      background-clip: text;  
      color: transparent;  
    }

    .dash-hero-text {  
      font-size: 13px;  
      color: var(--femme-gray);  
      max-width: 560px;  
    }

    .dash-hero-actions {  
      margin-top: 8px;  
      display: flex;  
      flex-wrap: wrap;  
      gap: 8px;  
    }

    .dash-hero-hint {  
      margin-top: 6px;  
      font-size: 11px;  
      color: var(--femme-gray);  
    }

    .dash-hero-right {  
      display: flex;  
      flex-direction: column;  
      gap: 10px;  
      font-size: 12px;  
    }

    .dash-hero-metrics {  
      display: grid;  
      grid-template-columns: repeat(3, minmax(0, 1fr));  
      gap: 10px;  
    }

    .metric-pill {  
      border-radius: 14px;  
      background: var(--femme-gray-light);  
      padding: 8px 10px;  
      display: flex;  
      flex-direction: column;  
      gap: 2px;  
    }

    .metric-pill strong {  
      color: var(--femme-purple);  
      font-size: 14px;  
    }

    .metric-label {  
      font-size: 11px;  
      color: var(--femme-gray);  
    }

    .dash-hero-badge {  
      display: inline-flex;  
      align-items: center;  
      gap: 6px;  
      padding: 5px 10px;  
      border-radius: 999px;  
      background: rgba(0, 188, 164, 0.06);  
      color: var(--femme-green);  
      font-size: 11px;  
      font-weight: 600;  
    }

    .dash-hero-badge span.dot {  
      width: 8px;  
      height: 8px;  
      border-radius: 999px;  
      background: var(--femme-green);  
    }

    /\* SEÇÕES / TÍTULOS \*/

    .section {  
      display: flex;  
      flex-direction: column;  
      gap: 12px;  
    }

    .section-header {  
      display: flex;  
      align-items: center;  
      justify-content: space-between;  
      gap: 8px;  
    }

    .section-header-main {  
      display: flex;  
      flex-direction: column;  
      gap: 3px;  
    }

    .section-kicker {  
      font-size: 10px;  
      text-transform: uppercase;  
      letter-spacing: 0.12em;  
      color: var(--femme-gray);  
    }

    .section-title {  
      font-size: 16px;  
      color: var(--femme-purple);  
      font-weight: 600;  
    }

    .section-subtitle {  
      font-size: 12px;  
      color: var(--femme-gray);  
    }

    .section-actions {  
      display: flex;  
      flex-wrap: wrap;  
      gap: 6px;  
      font-size: 11px;  
    }

    /\* GRADE PRINCIPAL DO DASHBOARD \*/

    .main-grid {  
      display: grid;  
      grid-template-columns: minmax(0, 1.5fr) minmax(0, 1.2fr);  
      gap: 18px;  
      align-items: flex-start;  
    }

    /\* CARD GENÉRICO \*/

    .card {  
      background: rgba(255, 255, 255, 0.96);  
      border-radius: var(--radius-lg);  
      box-shadow: var(--shadow-subtle);  
      padding: 14px 14px 12px;  
      font-size: 13px;  
    }

    /\* CARD – STATUS DA BASE \*/

    .base-status-header {  
      display: flex;  
      align-items: center;  
      gap: 8px;  
      margin-bottom: 10px;  
    }

    .status-pill {  
      padding: 3px 9px;  
      border-radius: 999px;  
      font-size: 11px;  
      font-weight: 600;  
      display: inline-flex;  
      align-items: center;  
      gap: 6px;  
    }

    .status-pill span.dot {  
      width: 8px;  
      height: 8px;  
      border-radius: 999px;  
    }

    .status-pill--green {  
      background: rgba(0, 188, 164, 0.08);  
      color: var(--femme-green);  
    }

    .status-pill--green span.dot {  
      background: var(--femme-green);  
    }

    .status-pill--yellow {  
      background: rgba(255, 191, 59, 0.12);  
      color: \#c58900;  
    }

    .status-pill--yellow span.dot {  
      background: \#ffbf3b;  
    }

    .status-pill--red {  
      background: rgba(220, 20, 60, 0.12);  
      color: \#c1123a;  
    }

    .status-pill--red span.dot {  
      background: \#c1123a;  
    }

    .base-status-message {  
      font-size: 12px;  
      color: var(--femme-gray);  
    }

    .base-checklist {  
      margin-top: 10px;  
      display: grid;  
      grid-template-columns: repeat(3, minmax(0, 1fr));  
      gap: 6px;  
      font-size: 11px;  
    }

    .base-check-item {  
      display: inline-flex;  
      align-items: center;  
      gap: 6px;  
      padding: 5px 8px;  
      border-radius: 999px;  
      background: var(--femme-gray-light);  
    }

    .base-check-item.ok {  
      background: rgba(0, 188, 164, 0.06);  
      color: var(--femme-green);  
    }

    .base-check-item.missing {  
      background: rgba(255, 215, 0, 0.08);  
      color: \#c58900;  
    }

    .base-check-item span.bullet {  
      font-size: 13px;  
    }

    .base-status-footer {  
      margin-top: 10px;  
      display: flex;  
      align-items: center;  
      justify-content: space-between;  
      gap: 8px;  
      font-size: 11px;  
    }

    .base-status-footer span {  
      color: var(--femme-gray);  
    }

    /\* CARD – FERRAMENTAS RÁPIDAS \*/

    .tools-grid {  
      margin-top: 8px;  
      display: grid;  
      grid-template-columns: repeat(3, minmax(0, 1fr));  
      gap: 10px;  
    }

    .tool-card {  
      border-radius: 16px;  
      background: var(--femme-gray-light);  
      padding: 10px 10px 9px;  
      display: flex;  
      flex-direction: column;  
      gap: 5px;  
      cursor: pointer;  
      transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease;  
    }

    .tool-card:hover {  
      transform: translateY(-2px);  
      box-shadow: 0 16px 32px rgba(20, 5, 36, 0.09);  
      background: \#ffffff;  
    }

    .tool-title-row {  
      display: flex;  
      align-items: center;  
      justify-content: space-between;  
      gap: 8px;  
    }

    .tool-icon {  
      width: 32px;  
      height: 32px;  
      border-radius: 999px;  
      display: inline-flex;  
      align-items: center;  
      justify-content: center;  
      background: rgba(122, 61, 138, 0.06);  
      color: var(--femme-purple);  
      font-size: 18px;  
    }

    .tool-title {  
      font-size: 13px;  
      font-weight: 600;  
      color: var(--femme-gray-dark);  
    }

    .tool-text {  
      font-size: 11px;  
      color: var(--femme-gray);  
    }

    .tool-cta {  
      margin-top: 4px;  
      font-size: 11px;  
      color: var(--femme-purple);  
      font-weight: 600;  
      display: inline-flex;  
      align-items: center;  
      gap: 4px;  
    }

    /\* CARD – FILA DE APROVAÇÃO \*/

    .approvals-table-wrapper {  
      margin-top: 6px;  
      border-radius: 12px;  
      background: var(--femme-gray-light);  
      padding: 8px;  
      max-height: 260px;  
      overflow: auto;  
    }

    table {  
      width: 100%;  
      border-collapse: collapse;  
      font-size: 11px;  
    }

    thead {  
      position: sticky;  
      top: 0;  
      background: var(--femme-gray-light);  
      z-index: 1;  
    }

    th,  
    td {  
      padding: 6px 6px;  
      text-align: left;  
      white-space: nowrap;  
    }

    th {  
      font-weight: 600;  
      color: var(--femme-gray);  
      border-bottom: 1px solid rgba(200, 200, 210, 0.8);  
    }

    tbody tr:nth-child(even) {  
      background: rgba(255, 255, 255, 0.6);  
    }

    tbody tr:nth-child(odd) {  
      background: rgba(255, 255, 255, 0.25);  
    }

    .badge-status {  
      padding: 2px 7px;  
      border-radius: 999px;  
      font-size: 10px;  
      font-weight: 600;  
      display: inline-flex;  
      align-items: center;  
      gap: 4px;  
    }

    .badge-status--in-review {  
      background: rgba(255, 191, 59, 0.16);  
      color: \#c58900;  
    }

    .badge-status--approved {  
      background: rgba(0, 188, 164, 0.12);  
      color: var(--femme-green);  
    }

    .badge-status--draft {  
      background: rgba(122, 61, 138, 0.1);  
      color: var(--femme-purple);  
    }

    .approval-actions {  
      display: inline-flex;  
      gap: 4px;  
    }

    .link-inline {  
      font-size: 11px;  
      color: var(--femme-purple);  
      font-weight: 600;  
      cursor: pointer;  
    }

    /\* CARD – SNAPSHOT DE DESEMPENHO \*/

    .snapshot-header-row {  
      display: flex;  
      align-items: center;  
      justify-content: space-between;  
      gap: 8px;  
      margin-bottom: 6px;  
    }

    .snapshot-period {  
      font-size: 12px;  
      color: var(--femme-gray);  
    }

    .snapshot-tags {  
      display: flex;  
      flex-wrap: wrap;  
      gap: 4px;  
      font-size: 10px;  
    }

    .snapshot-tag {  
      padding: 3px 7px;  
      border-radius: 999px;  
      background: rgba(122, 61, 138, 0.06);  
      color: var(--femme-purple);  
      font-weight: 500;  
    }

    .snapshot-content {  
      margin-top: 6px;  
      font-size: 12px;  
      color: var(--femme-gray-dark);  
    }

    .snapshot-list {  
      margin-top: 6px;  
      padding-left: 14px;  
      font-size: 11px;  
      color: var(--femme-gray);  
    }

    .snapshot-footer {  
      margin-top: 8px;  
      display: flex;  
      justify-content: space-between;  
      align-items: center;  
      gap: 8px;  
      font-size: 11px;  
    }

    /\* CARD – ATIVIDADE RECENTE \*/

    .activity-list {  
      margin-top: 6px;  
      font-size: 11px;  
      display: flex;  
      flex-direction: column;  
      gap: 6px;  
      max-height: 210px;  
      overflow: auto;  
    }

    .activity-item {  
      padding: 6px 8px;  
      border-radius: 999px;  
      background: var(--femme-gray-light);  
      display: flex;  
      justify-content: space-between;  
      align-items: center;  
      gap: 8px;  
    }

    .activity-main {  
      display: flex;  
      flex-direction: column;  
      gap: 2px;  
    }

    .activity-title {  
      font-weight: 600;  
      color: var(--femme-gray-dark);  
    }

    .activity-meta {  
      font-size: 10px;  
      color: var(--femme-gray);  
    }

    .activity-label {  
      font-size: 10px;  
      padding: 2px 7px;  
      border-radius: 999px;  
      font-weight: 600;  
    }

    .activity-label--approved {  
      background: rgba(0, 188, 164, 0.12);  
      color: var(--femme-green);  
    }

    .activity-label--created {  
      background: rgba(122, 61, 138, 0.1);  
      color: var(--femme-purple);  
    }

    .activity-label--sent {  
      background: rgba(255, 191, 59, 0.16);  
      color: \#c58900;  
    }

    /\* RESPONSIVO \*/

    @media (max-width: 1024px) {  
      .shell {  
        grid-template-columns: minmax(0, 1fr);  
      }

      .sidebar {  
        order: \-1;  
        flex-direction: row;  
        flex-wrap: wrap;  
      }

      .sidebar-section-title {  
        flex-basis: 100%;  
      }

      .dash-hero {  
        grid-template-columns: minmax(0, 1fr);  
      }

      .main-grid {  
        grid-template-columns: minmax(0, 1fr);  
      }

      .base-checklist {  
        grid-template-columns: repeat(2, minmax(0, 1fr));  
      }  
    }

    @media (max-width: 720px) {  
      .header-inner {  
        padding-inline: 14px;  
      }

      .shell {  
        padding-inline: 14px;  
      }

      .dash-hero-title {  
        font-size: 18px;  
      }

      .tools-grid {  
        grid-template-columns: minmax(0, 1fr);  
      }

      .base-checklist {  
        grid-template-columns: minmax(0, 1fr);  
      }  
    }  
  \</style\>  
\</head\>  
\<body\>  
\<div class="page"\>

  \<\!-- HEADER \--\>  
  \<header\>  
    \<div class="header-inner"\>  
      \<div class="brand"\>  
        \<div class="brand-logo"\>F\</div\>  
        \<div class="brand-text"\>  
          \<div class="name"\>FEMME\</div\>  
          \<div class="tagline"\>Painel de Marketing & Insights\</div\>  
        \</div\>  
      \</div\>

      \<div class="header-right"\>  
        \<span class="header-badge-env"\>Ambiente interno\</span\>  
        \<div class="user-info"\>  
          \<div class="user-avatar"\>L\</div\>  
          \<div\>  
            \<div style="font-weight:600;"\>Luciana\</div\>  
            \<div style="font-size:11px; color:var(--femme-gray);"\>Marketing FEMME\</div\>  
          \</div\>  
        \</div\>  
      \</div\>  
    \</div\>  
  \</header\>

  \<\!-- LAYOUT PRINCIPAL \--\>  
  \<div class="shell"\>  
    \<\!-- SIDEBAR \--\>  
    \<aside class="sidebar"\>  
      \<div\>  
        \<div class="sidebar-section-title"\>Navegação\</div\>  
        \<nav class="sidebar-nav"\>  
          \<div class="sidebar-link active"\>  
            \<span class="icon"\>🏠\</span\>  
            \<span\>Dashboard\</span\>  
          \</div\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>💜\</span\>  
            \<span\>Base FEMME\</span\>  
          \</div\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>🧰\</span\>  
            \<span\>Ferramentas\</span\>  
          \</div\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>📄\</span\>  
            \<span\>Conteúdos gerados\</span\>  
          \</div\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>📊\</span\>  
            \<span\>Dados & relatórios\</span\>  
          \</div\>  
        \</nav\>  
      \</div\>

      \<div class="sidebar-divider"\>\</div\>

      \<div\>  
        \<div class="sidebar-section-title"\>Administração\</div\>  
        \<nav class="sidebar-nav"\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>👥\</span\>  
            \<span\>Usuários & permissões\</span\>  
          \</div\>  
          \<div class="sidebar-link"\>  
            \<span class="icon"\>⚙\</span\>  
            \<span\>Configurações\</span\>  
          \</div\>  
        \</nav\>  
      \</div\>  
    \</aside\>

    \<\!-- CONTEÚDO PRINCIPAL \--\>  
    \<main class="main"\>  
      \<\!-- HERO DASHBOARD \--\>  
      \<section class="dash-hero"\>  
        \<div class="dash-hero-left"\>  
          \<div class="dash-hero-kicker"\>  
            \<span class="dash-hero-kicker-dot"\>\</span\>  
            FEMME – Coração do Marketing  
          \</div\>  
          \<h1 class="dash-hero-title"\>  
            Bem-vinda ao painel de \<span class="highlight"\>Inteligência de Marca & Dados\</span\>.  
          \</h1\>  
          \<p class="dash-hero-text"\>  
            Aqui você conecta a base de conhecimento da marca, dados de desempenho e ferramentas de IA  
            para criar campanhas, conteúdos e decisões alinhadas ao FEMME.  
          \</p\>  
          \<div class="dash-hero-actions"\>  
            \<button class="btn btn-primary"\>  
              ✏ Gerar post para redes sociais  
            \</button\>  
            \<button class="btn btn-outline"\>  
              📈 Gerar insight de desempenho  
            \</button\>  
          \</div\>  
          \<p class="dash-hero-hint"\>  
            Tudo o que você cria aqui fica registrado com histórico, status de aprovação e relação direta  
            com a Base FEMME.  
          \</p\>  
        \</div\>

        \<div class="dash-hero-right"\>  
          \<div class="dash-hero-metrics"\>  
            \<div class="metric-pill"\>  
              \<strong\>24\</strong\>  
              \<span class="metric-label"\>Conteúdos em revisão\</span\>  
            \</div\>  
            \<div class="metric-pill"\>  
              \<strong\>128\</strong\>  
              \<span class="metric-label"\>Conteúdos aprovados · últimos 90 dias\</span\>  
            \</div\>  
            \<div class="metric-pill"\>  
              \<strong\>Nov/2025\</strong\>  
              \<span class="metric-label"\>Snapshot de desempenho ativo\</span\>  
            \</div\>  
          \</div\>  
          \<div class="dash-hero-badge"\>  
            \<span class="dot"\>\</span\>  
            IA conectada à Base FEMME e dados de negócio  
          \</div\>  
        \</div\>  
      \</section\>

      \<\!-- GRID PRINCIPAL \--\>  
      \<div class="main-grid"\>  
        \<\!-- COLUNA ESQUERDA \--\>  
        \<div class="section"\>  
          \<\!-- STATUS DA BASE \--\>  
          \<section class="card"\>  
            \<div class="section-header"\>  
              \<div class="section-header-main"\>  
                \<div class="section-kicker"\>Base de conhecimento\</div\>  
                \<div class="section-title"\>Status da Base FEMME\</div\>  
              \</div\>  
              \<div class="section-actions"\>  
                \<button class="btn btn-outline" style="padding:5px 10px;"\>  
                  ✏ Editar Base FEMME  
                \</button\>  
              \</div\>  
            \</div\>

            \<div class="base-status-header"\>  
              \<\!-- Trocar a classe conforme cálculo real: status-pill--green / \--yellow / \--red \--\>  
              \<div class="status-pill status-pill--yellow"\>  
                \<span class="dot"\>\</span\>  
                Base parcialmente preenchida  
              \</div\>  
              \<p class="base-status-message"\>  
                Alguns blocos ainda podem ser aprofundados para melhorar a qualidade dos conteúdos gerados.  
              \</p\>  
            \</div\>

            \<div class="base-checklist"\>  
              \<div class="base-check-item ok"\>  
                \<span class="bullet"\>✔\</span\>  
                Institucional & posicionamento  
              \</div\>  
              \<div class="base-check-item missing"\>  
                \<span class="bullet"\>•\</span\>  
                Públicos & segmentos internos  
              \</div\>  
              \<div class="base-check-item ok"\>  
                \<span class="bullet"\>✔\</span\>  
                Tom de voz externo  
              \</div\>  
              \<div class="base-check-item missing"\>  
                \<span class="bullet"\>•\</span\>  
                Tom de voz para comunicação interna  
              \</div\>  
              \<div class="base-check-item ok"\>  
                \<span class="bullet"\>✔\</span\>  
                Identidade visual (cores, logos, referências)  
              \</div\>  
              \<div class="base-check-item ok"\>  
                \<span class="bullet"\>✔\</span\>  
                Bloco de dados & insights (snapshot ativo)  
              \</div\>  
            \</div\>

            \<div class="base-status-footer"\>  
              \<span\>  
                Atualizado em: \<strong\>04/12/2025\</strong\> · Responsável: \<strong\>Marketing FEMME\</strong\>  
              \</span\>  
              \<a href="\#" class="link-inline"\>Ver detalhes da Base →\</a\>  
            \</div\>  
          \</section\>

          \<\!-- FERRAMENTAS RÁPIDAS \--\>  
          \<section class="card"\>  
            \<div class="section-header"\>  
              \<div class="section-header-main"\>  
                \<div class="section-kicker"\>Ferramentas\</div\>  
                \<div class="section-title"\>O que você quer fazer agora?\</div\>  
                \<div class="section-subtitle"\>  
                  Comece um fluxo de criação ou análise já conectado à Base FEMME e aos dados do período.  
                \</div\>  
              \</div\>  
            \</div\>

            \<div class="tools-grid"\>  
              \<\!-- Gerar post \--\>  
              \<article class="tool-card"\>  
                \<div class="tool-title-row"\>  
                  \<div class="tool-icon"\>✏\</div\>  
                  \<div class="tool-title"\>Gerar post redes sociais\</div\>  
                \</div\>  
                \<p class="tool-text"\>  
                  Crie textos e briefs visuais alinhados à identidade FEMME para Instagram, Facebook e LinkedIn.  
                \</p\>  
                \<div class="tool-cta"\>  
                  Abrir ferramenta →  
                \</div\>  
              \</article\>

              \<\!-- Gerar insight \--\>  
              \<article class="tool-card"\>  
                \<div class="tool-title-row"\>  
                  \<div class="tool-icon"\>📈\</div\>  
                  \<div class="tool-title"\>Gerar insight de desempenho\</div\>  
                \</div\>  
                \<p class="tool-text"\>  
                  Transforme o snapshot de exames, unidades e contatos em análises e oportunidades de campanha.  
                \</p\>  
                \<div class="tool-cta"\>  
                  Gerar insight →  
                \</div\>  
              \</article\>

              \<\!-- Ver conteúdos \--\>  
              \<article class="tool-card"\>  
                \<div class="tool-title-row"\>  
                  \<div class="tool-icon"\>📄\</div\>  
                  \<div class="tool-title"\>Ver conteúdos gerados\</div\>  
                \</div\>  
                \<p class="tool-text"\>  
                  Acompanhe tudo que já foi criado pela IA, com status de aprovação e histórico de revisões.  
                \</p\>  
                \<div class="tool-cta"\>  
                  Abrir lista →  
                \</div\>  
              \</article\>  
            \</div\>  
          \</section\>

          \<\!-- FILA DE APROVAÇÃO \--\>  
          \<section class="card"\>  
            \<div class="section-header"\>  
              \<div class="section-header-main"\>  
                \<div class="section-kicker"\>Workflow\</div\>  
                \<div class="section-title"\>Conteúdos em revisão\</div\>  
                \<div class="section-subtitle"\>  
                  Itens que aguardam aprovação para serem usados em campanhas, canais ou comunicação interna.  
                \</div\>  
              \</div\>  
              \<div class="section-actions"\>  
                \<span\>Em revisão: \<strong\>7\</strong\>\</span\>  
              \</div\>  
            \</div\>

            \<div class="approvals-table-wrapper"\>  
              \<table\>  
                \<thead\>  
                  \<tr\>  
                    \<th\>Título\</th\>  
                    \<th\>Tipo\</th\>  
                    \<th\>Canal\</th\>  
                    \<th\>Status\</th\>  
                    \<th\>Criado por\</th\>  
                    \<th\>Data\</th\>  
                    \<th\>Ações\</th\>  
                  \</tr\>  
                \</thead\>  
                \<tbody\>  
                  \<tr\>  
                    \<td\>Outubro Rosa – ultrassom e mamografia\</td\>  
                    \<td\>Post social\</td\>  
                    \<td\>Instagram feed\</td\>  
                    \<td\>  
                      \<span class="badge-status badge-status--in-review"\>Em revisão\</span\>  
                    \</td\>  
                    \<td\>Ana Souza\</td\>  
                    \<td\>03/12 · 18h20\</td\>  
                    \<td\>  
                      \<div class="approval-actions"\>  
                        \<span class="link-inline"\>Ver\</span\>  
                        \<span class="link-inline"\>Aprovar\</span\>  
                        \<span class="link-inline"\>Reprovar\</span\>  
                      \</div\>  
                    \</td\>  
                  \</tr\>  
                  \<tr\>  
                    \<td\>Insight desempenho – Nov/2025\</td\>  
                    \<td\>Relatório\</td\>  
                    \<td\>Resumo diretoria\</td\>  
                    \<td\>  
                      \<span class="badge-status badge-status--in-review"\>Em revisão\</span\>  
                    \</td\>  
                    \<td\>Luciana\</td\>  
                    \<td\>03/12 · 09h10\</td\>  
                    \<td\>  
                      \<div class="approval-actions"\>  
                        \<span class="link-inline"\>Ver\</span\>  
                        \<span class="link-inline"\>Aprovar\</span\>  
                        \<span class="link-inline"\>Reprovar\</span\>  
                      \</div\>  
                    \</td\>  
                  \</tr\>  
                  \<tr\>  
                    \<td\>Comunicado interno – nova jornada portal\</td\>  
                    \<td\>Comunicado interno\</td\>  
                    \<td\>E-mail colaboradores\</td\>  
                    \<td\>  
                      \<span class="badge-status badge-status--draft"\>Rascunho\</span\>  
                    \</td\>  
                    \<td\>Equipe Treinamento\</td\>  
                    \<td\>02/12 · 15h40\</td\>  
                    \<td\>  
                      \<div class="approval-actions"\>  
                        \<span class="link-inline"\>Ver\</span\>  
                      \</div\>  
                    \</td\>  
                  \</tr\>  
                  \<\!-- Linhas adicionais entrariam aqui dinamicamente \--\>  
                \</tbody\>  
              \</table\>  
            \</div\>  
          \</section\>  
        \</div\>

        \<\!-- COLUNA DIREITA \--\>  
        \<div class="section"\>  
          \<\!-- SNAPSHOT DE DESEMPENHO \--\>  
          \<section class="card"\>  
            \<div class="section-header"\>  
              \<div class="section-header-main"\>  
                \<div class="section-kicker"\>Dados & insights\</div\>  
                \<div class="section-title"\>Desempenho recente – FEMME\</div\>  
              \</div\>  
            \</div\>

            \<div class="snapshot-header-row"\>  
              \<div class="snapshot-period"\>  
                Snapshot ativo: \<strong\>Nov/2025 · Mensal\</strong\>  
              \</div\>  
              \<div class="snapshot-tags"\>  
                \<span class="snapshot-tag"\>Top exames preventivos\</span\>  
                \<span class="snapshot-tag"\>Unidades em crescimento\</span\>  
              \</div\>  
            \</div\>

            \<div class="snapshot-content"\>  
              \<p\>  
                O período de \<strong\>Novembro/2025\</strong\> apresentou crescimento relevante em exames  
                preventivos (papanicolau e mamografia), especialmente nas unidades  
                \<strong\>Paulista\</strong\> e \<strong\>Moema\</strong\>. Houve aumento na procura por  
                agendamentos digitais e crescimento nos contatos relacionados a preparo de exame.  
              \</p\>

              \<ul class="snapshot-list"\>  
                \<li\>\<strong\>Papanicolau\</strong\> – exame com maior volume no período.\</li\>  
                \<li\>\<strong\>Mamografia\</strong\> – crescimento consistente nas campanhas de rastreamento.\</li\>  
                \<li\>Unidade \<strong\>Paulista\</strong\> com maior taxa de crescimento entre todas as unidades.\</li\>  
              \</ul\>  
            \</div\>

            \<div class="snapshot-footer"\>  
              \<span\>Última atualização do snapshot: \<strong\>02/12/2025\</strong\>\</span\>  
              \<button class="btn btn-outline" style="padding:6px 10px; font-size:11px;"\>  
                📈 Gerar insight detalhado  
              \</button\>  
            \</div\>  
          \</section\>

          \<\!-- ATIVIDADE RECENTE \--\>  
          \<section class="card"\>  
            \<div class="section-header"\>  
              \<div class="section-header-main"\>  
                \<div class="section-kicker"\>Histórico\</div\>  
                \<div class="section-title"\>Atividade recente\</div\>  
                \<div class="section-subtitle"\>  
                  Últimas ações de criação, envio para revisão e aprovação feitas pela equipe.  
                \</div\>  
              \</div\>  
            \</div\>

            \<div class="activity-list"\>  
              \<div class="activity-item"\>  
                \<div class="activity-main"\>  
                  \<div class="activity-title"\>  
                    \[Aprovado\] Post – Outubro Rosa · ultrassom e mamografia  
                  \</div\>  
                  \<div class="activity-meta"\>  
                    Aprovado por \<strong\>Ana Souza\</strong\> · 04/12/2025 · 18h10  
                  \</div\>  
                \</div\>  
                \<span class="activity-label activity-label--approved"\>  
                  Aprovado  
                \</span\>  
              \</div\>

              \<div class="activity-item"\>  
                \<div class="activity-main"\>  
                  \<div class="activity-title"\>  
                    \[Enviado para revisão\] Insight – Nov/2025 (diretoria)  
                  \</div\>  
                  \<div class="activity-meta"\>  
                    Gerado por \<strong\>Luciana\</strong\> · 03/12/2025 · 09h10  
                  \</div\>  
                \</div\>  
                \<span class="activity-label activity-label--sent"\>  
                  Enviado  
                \</span\>  
              \</div\>

              \<div class="activity-item"\>  
                \<div class="activity-main"\>  
                  \<div class="activity-title"\>  
                    \[Criado\] Comunicando nova jornada do portal de resultados  
                  \</div\>  
                  \<div class="activity-meta"\>  
                    Equipe Treinamento · 02/12/2025 · 15h40  
                  \</div\>  
                \</div\>  
                \<span class="activity-label activity-label--created"\>  
                  Criado  
                \</span\>  
              \</div\>

              \<div class="activity-item"\>  
                \<div class="activity-main"\>  
                  \<div class="activity-title"\>  
                    \[Aprovado\] Post – Vacinação HPV para adolescentes  
                  \</div\>  
                  \<div class="activity-meta"\>  
                    Aprovado por \<strong\>Qualidade FEMME\</strong\> · 01/12/2025 · 11h05  
                  \</div\>  
                \</div\>  
                \<span class="activity-label activity-label--approved"\>  
                  Aprovado  
                \</span\>  
              \</div\>  
            \</div\>  
          \</section\>  
        \</div\>  
      \</div\>  
    \</main\>  
  \</div\>

\</div\>  
\</body\>  
\</html\>

---

# **B) Autenticação e Permissões (Marketing, Treinamento, Qualidade…)**

Agora, como controlar **quem vê o quê e faz o quê**.

## **1\. Papéis principais (mínimo viável)**

Pra começar, eu usaria **Groups do Django**:

* `ADMIN_FEMME`

* `MARKETING`

* `TREINAMENTO`

* `QUALIDADE`

Depois, se quiser granular ainda mais, dá pra criar permissões específicas.

---

## **2\. Como usar Groups do Django**

No `settings.py`, você já tem o `AUTH_USER_MODEL`.  
 A ideia:

* Usuário pertence a 1+ grupos.

* A permissão é checada via `user.groups.filter(name="...").exists()` ou via `user.has_perm()`.

Você pode criar um **helper**:

`def user_in_group(user, group_name: str) -> bool:`  
    `return user.is_authenticated and user.groups.filter(name=group_name).exists()`

---

## **3\. Perfis de poder (quem pode o quê)**

### **Marketing**

* Pode:

  * Criar conteúdo (Ferramenta 1, 2 etc.)

  * Editar BrandCore (talvez só `MARKETING` \+ `ADMIN_FEMME`)

  * Enviar para revisão

### **Treinamento**

* Pode:

  * Criar conteúdos internos (futuras ferramentas)

  * Ver dados/insights

  * Talvez aprovar apenas comunicações internas

### **Qualidade**

* Pode:

  * Ver fila de aprovação

  * Aprovar / reprovar conteúdos (dependendo do tipo)

  * Ver histórico

### **Admin FEMME**

* Pode tudo:

  * Gerenciar usuários, grupos, BrandCore, snapshots etc.

---

## **4\. Permissões na API (DRF)**

Você pode criar **permission classes** específicas.

Exemplo: uma permission genérica para “pode aprovar conteúdos”:

`# permissions.py`  
`from rest_framework.permissions import BasePermission`  
`from .utils import user_in_group  # helper`

`class CanReviewContent(BasePermission):`  
    `"""`  
    `Permite acesso a usuários de Marketing (líder) e Qualidade.`  
    `Ajuste conforme sua política real.`  
    `"""`  
    `def has_permission(self, request, view):`  
        `user = request.user`  
        `return user_in_group(user, "ADMIN_FEMME") \`  
            `or user_in_group(user, "QUALIDADE") \`  
            `or user_in_group(user, "MARKETING")  # se quiser restringir ainda mais, crie subgrupo`

E pra geração de conteúdo (Ferramentas):

`class CanGenerateContent(BasePermission):`  
    `def has_permission(self, request, view):`  
        `user = request.user`  
        `return user_in_group(user, "ADMIN_FEMME") \`  
            `or user_in_group(user, "MARKETING") \`  
            `or user_in_group(user, "TREINAMENTO")`

Depois, na view:

`from .permissions import CanGenerateContent, CanReviewContent`

`class GerarPostSocialView(APIView):`  
    `permission_classes = [permissions.IsAuthenticated, CanGenerateContent]`  
    `# ...`

`class AprovarConteudoView(APIView):`  
    `permission_classes = [permissions.IsAuthenticated, CanReviewContent]`  
    `# ...`

---

## **5\. Ligando usuários à BrandCore (no futuro, multi-org)**

Hoje você está focada em **FEMME**, mas já dá pra preparar pra multi-brand no IAMKT-style.

Modelo simples:

`class BrandCoreUserRole(models.Model):`  
    `ROLE_CHOICES = [`  
        `("OWNER", "Responsável principal"),`  
        `("EDITOR", "Editor"),`  
        `("VIEWER", "Visualizador"),`  
    `]`

    `brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name="user_roles")`  
    `user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="brand_roles")`  
    `role = models.CharField(max_length=20, choices=ROLE_CHOICES)`

    `class Meta:`  
        `unique_together = ("brand_core", "user")`

No contexto FEMME:

* Você pode ter um único `BrandCore` (“FEMME Global”) com vários `BrandCoreUserRole`.

* E na hora de checar permissão de edição da base:

`def user_can_edit_brandcore(user, brand_core) -> bool:`  
    `if user_in_group(user, "ADMIN_FEMME"):`  
        `return True`  
    `return brand_core.user_roles.filter(user=user, role__in=["OWNER", "EDITOR"]).exists()`

---

## **6\. Autenticação em si (login)**

Pra MVP, você pode:

* Usar **login padrão do Django** (username/senha) \+ DRF Token/Auth ou JWT.

* Se o FEMME tiver SSO (AD, OAuth corporativo), isso vira etapa 2\.

