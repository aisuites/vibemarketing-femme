# VIBEMKT - Plataforma de Marketing com IA

Sistema de gestão de conhecimento e geração de conteúdo com IA para o FEMME.

## 🎯 Objetivo

Plataforma corporativa que centraliza a base de conhecimento da marca FEMME e utiliza LLMs para gerar conteúdos de marketing (externo e interno) alinhados com a identidade, tom de voz e dados da empresa.

## 🏗️ Arquitetura

- **Backend**: Django 5.2.8
- **Banco de Dados**: PostgreSQL (vibemkt_db)
- **Python**: 3.12
- **Porta**: 8002

## 📦 Instalação

### 1. Ativar ambiente virtual

```bash
source .venv/bin/activate
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente

O arquivo `.env` já está configurado com:
- Banco de dados PostgreSQL isolado
- Credenciais de desenvolvimento
- Debug mode ativado

### 4. Executar migrações

```bash
python manage.py migrate
```

### 5. Criar superusuário (se necessário)

```bash
python manage.py createsuperuser
```

Credenciais padrão:
- Username: `admin`
- Password: `admin123`

### 6. Iniciar servidor

```bash
python manage.py runserver 8002
```

Acesse: http://127.0.0.1:8002/admin/

## 📊 Estrutura da Base de Conhecimento

### BrandCore (Núcleo da Marca)
- Informações institucionais (missão, visão, propósito)
- Pilares estratégicos
- Diferenciais

### Segmentos de Público
- Definição de personas
- Dores e objetivos
- Linguagem recomendada

### Tom de Voz
- **Externo**: comunicação com mercado
- **Interno**: comunicação com colaboradores
- Frases-âncora e palavras vetadas

### Identidade Visual
- Paleta de cores (principal e secundária)
- Tipografia
- Estilo de imagens
- Referências visuais

### Campanhas
- Planejamento e gestão de campanhas
- Tracking de status
- Mensagens centrais

## 🔧 Funcionalidades Implementadas

### ✅ MVP - Fase 1

- [x] Models completos da base de conhecimento
- [x] Django Admin com inlines organizados
- [x] Serviço de contexto para IA (`build_brandcore_context`)
- [x] Banco de dados PostgreSQL isolado
- [x] Sistema de permissões básico

### 🚧 Em Desenvolvimento

- [ ] Ferramenta: Gerar Post para Redes Sociais
- [ ] Integração com OpenAI API
- [ ] Sistema de aprovação de conteúdos
- [ ] Dashboard de métricas
- [ ] Integração com dados externos (Salesforce, etc.)

## 🗄️ Banco de Dados

**Database**: `vibemkt_db`  
**User**: `vibemkt_user`  
**Host**: `localhost`  
**Port**: `5432`

### Isolamento
O banco de dados é completamente isolado dos outros projetos:
- `femme_local` (BOT)
- `femme_db` (app-gestante)

## 📝 Uso do Serviço de Contexto

```python
from core.models import BrandCore
from core.services.brandcore_context import build_brandcore_context, build_compact_context

# Obter contexto completo em JSON
brand_core = BrandCore.objects.get(nome="FEMME Global")
context = build_brandcore_context(brand_core)

# Obter contexto compacto em texto para prompts
compact_text = build_compact_context(brand_core, contexto="EXTERNO")
```

## 🔐 Segurança

- Variáveis sensíveis em `.env` (não versionado)
- SECRET_KEY única por ambiente
- DEBUG=True apenas em desenvolvimento
- Banco de dados com usuário dedicado

## 📚 Próximos Passos

1. Alimentar base de conhecimento via Admin
2. Implementar primeira ferramenta de geração de conteúdo
3. Integrar com OpenAI API
4. Criar workflow de aprovação
5. Desenvolver dashboard customizado
6. Integrar com n8n para automações

## 🤝 Equipe

- **Admin Global**: Gestão completa do sistema
- **Gestor de Marketing**: Edição da base e aprovação
- **Equipe de Marketing**: Alimentação e geração de conteúdo
- **Treinamento**: Uso para materiais internos
- **Qualidade**: Revisão e compliance

## 📞 Suporte

Para dúvidas ou problemas, consulte a documentação em `PRIMEIROS PASSOS VIBEMKT.md`.
