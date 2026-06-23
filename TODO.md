# TODO — Migração Profesora Luna (MVC + Flask + React Native)

## ✅ Objetivo
Migrar de **FastAPI + Streamlit** para **Flask + HTML/CSS + React Native** seguindo o padrão **MVC**, com autenticação de usuários.

---

## 1. Reestruturação do Projeto — Modelo MVC

### 1.1 Estrutura de Diretórios
- [x] Criar estrutura MVC no backend:
  ```
  backend/
  ├── app/
  │   ├── __init__.py
  │   ├── config.py
  │   ├── models/          # Modelos (SQLAlchemy)
  │   │   ├── __init__.py
  │   │   ├── user.py
  │   │   ├── conversation.py
  │   │   └── exercise_history.py
  │   ├── views/           # Rotas/Controllers
  │   │   ├── __init__.py
  │   │   ├── auth_views.py
  │   │   ├── chat_views.py
  │   │   ├── exercise_views.py
  │   │   ├── translate_views.py
  │   │   ├── dictionary_views.py
  │   │   └── main_views.py
  │   ├── services/        # Regras de negócio
  │   │   └── __init__.py
  │   ├── templates/       # HTML (Jinja2)
  │   │   ├── auth/
  │   │   ├── chat/
  │   │   ├── exercise/
  │   │   ├── translate/
  │   │   └── dictionary/
  │   └── static/          # CSS, JS, imagens
  │       ├── css/
  │       └── js/
  ├── migrations/
  ├── requirements.txt
  └── run.py
  ```

## 2. Backend — Flask + MVC

### 2.1 Configuração Inicial
- [x] Substituir FastAPI por Flask no `requirements.txt`
- [x] Adicionar dependências: `flask`, `flask-login`, `flask-sqlalchemy`, `flask-migrate`, `flask-bcrypt`, `flask-wtf`
- [x] Criar `config.py` com configurações do Flask, DB e secret key
- [x] Criar `app/__init__.py` com factory pattern (create_app)

### 2.2 Modelos (Models)
- [x] **User**: id, username, email, password_hash, level, created_at
- [ ] **User**: +xp, +last_active_date (para streak e progresso)
- [x] **Conversation**: id, user_id, messages (JSON), created_at, updated_at
- [x] **ExerciseHistory**: id, user_id, topic, level, exercise_content, answer, correction, created_at

### 2.3 Autenticação (Auth)
- [x] Implementar `auth_service.py` — registro, login, logout
- [x] Implementar `auth_views.py` — rotas `/login`, `/register`, `/logout`
- [x] Criar templates: `login.html`, `register.html`
- [x] Proteger rotas com `@login_required`
- [x] Hash de senhas com bcrypt

### 2.4 Views (Controllers / Rotas)
- [x] `chat_views.py` — `/chat` (GET/POST), mantendo integração com Groq LLM
- [x] `exercise_views.py` — `/exercise` (GET/POST), `/correct` (POST)
- [x] `translate_views.py` — `/translate` (GET/POST)
- [x] `dictionary_views.py` — `/dictionary` (POST)
- [x] `main_views.py` — rotas principais (home, dashboard)

### 2.5 Services (Regras de Negócio)
- [x] `llm_service.py` — abstrair chamadas ao Groq (reaproveitar lógica do `ProfesorLuna`)
- [x] `auth_service.py` — lógica de autenticação

## 3. Frontend Web — HTML + CSS

### 3.1 Layout Base
- [x] `base.html` — template base com nav, sidebar, footer
- [x] CSS responsivo (mobile-first)
- [x] Design system: cores, tipografia, cards (manter estética atual)

### 3.2 Páginas
- [x] **Login / Register** — formulários com validação
- [x] **Dashboard** — visão geral do aluno (nível, progresso)
- [ ] **Dashboard v2** — analytics completo: gráfico semanal, progresso, metas, feed
- [x] **Chat** — interface de conversa com a Profesora Luna
- [x] **Exercícios** — gerar e responder exercícios
- [x] **Tradução** — tradutor com explicações
- [x] **Dicionário** — busca contextual
- [x] **Perfil** — editar nível, dados do usuário

## 4. Frontend Mobile — React Native

### 4.1 Configuração Inicial
- [x] Inicializar projeto React Native (expo ou CLI)
- [x] Configurar navegação (React Navigation)
- [x] Configurar axios para chamadas à API Flask

### 4.2 Telas (Screens)
- [x] **LoginScreen** / **RegisterScreen**
- [x] **DashboardScreen**
- [x] **ChatScreen** — mensagens com a Profesora Luna
- [x] **ExerciseScreen** — gerar e responder exercícios
- [x] **TranslateScreen** — tradução PT ↔ ES
- [x] **DictionaryScreen** — busca contextual
- [x] **ProfileScreen** — gerenciar nível e dados

### 4.3 Componentes Compartilhados
- [x] MessageBubble (chat)
- [x] LevelBadge
- [x] LoadingSpinner
- [x] ErrorBoundary

## 5. API — Endpoints (Flask REST)

- [x] `GET /api/health` — health check
- [x] `POST /api/auth/register`
- [x] `POST /api/auth/login`
- [x] `GET /api/auth/me` — dados do usuário logado
- [x] `POST /api/chat` — conversar com Luna
- [x] `POST /api/exercise` — gerar exercício
- [x] `POST /api/correct` — corrigir respostas
- [x] `POST /api/translate` — traduzir
- [x] `POST /api/dictionary` — buscar palavra
- [x] `PUT /api/user/level` — alterar nível

## 6. Banco de Dados

- [x] Configurar SQLite (dev) / PostgreSQL (prod)
- [x] Criar migrations com Flask-Migrate
- [x] Modelar entidades (User, Conversation, ExerciseHistory)

## 7. CSS / Design

- [x] Manter identidade visual atual (cores bordô, dourado, serifado)
- [x] Adaptar CSS do Streamlit para HTML puro + CSS customizado
- [x] Versão responsiva (desktop e mobile web)

## 8. Segurança

- [x] Proteger rotas da API com JWT (para React Native) e session (para web)
- [x] Validar inputs (WTF-Forms / validação customizada + bleached)
- [x] Rate limiting nos endpoints de LLM e auth (Flask-Limiter)
- [x] Sanitizar saída do LLM antes de renderizar (bleach + Jinja2 filter)
- [x] Security headers (CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy)
- [x] CORS configurado para mobile
- [x] JWT Bearer token nos endpoints da API

## 9. Testes

- [x] Testes unitários — AuthService (validação, registro, login, token)
- [x] Testes de integração — API endpoints com LLM mockado
- [x] Testes de autenticação — session + JWT, registro, login, logout
- [x] Testes de segurança — JWT, sanitize, headers, validação de inputs
- [x] Testes de rotas web — renderização de páginas, 404, CSS

## 10. Docker & Deploy

### 10.1 Dockerização do Backend
- [ ] `Dockerfile` — Python 3.11 slim, instalar dependências, expor porta 8000
- [ ] `docker-compose.yml` — backend + banco (PostgreSQL) + variáveis de ambiente
- [ ] `.dockerignore` — excluir __pycache__, .venv, .env, node_modules, mobile/
- [ ] Healthcheck no Dockerfile (curl ao /api/health)
- [ ] Usar Gunicorn como WSGI server (production) no Dockerfile

### 10.2 Dockerização do Mobile (React Native)
- [ ] `Dockerfile` para build do Expo (node + EAS Build)
- [ ] Script de build automatizado (`docker compose run mobile-build`)

### 10.3 Deploy em Produção
- [ ] Configurar `config.py` com PostgreSQL via variáveis de ambiente
- [ ] Scripts de migração automática (flask db upgrade no entrypoint)
- [ ] Configurar CORS para domínio de produção
- [ ] Nginx reverse proxy (ou Traefik) — SSL, static files, rate limit
- [ ] Variáveis de ambiente: `GROQ_API_KEY`, `SECRET_KEY`, `DATABASE_URL`, `FLASK_ENV`
- [ ] CI/CD — GitHub Actions: lint → test → build Docker → push registry

## 11. Dashboard Analytics

### 11.1 Modelo
- [ ] Adicionar `xp` (Integer, default=0) e `last_active_date` (Date, nullable) ao User
- [ ] Criar migration flask db upgrade

### 11.2 Métricas (main_views.py)
- [ ] Total de conversas realizadas
- [ ] Total de mensagens trocadas (soma dos JSONs de Conversation)
- [ ] Atividade por dia (últimos 7 dias) — para gráfico de barras
- [ ] Tópicos mais estudados (agregar ExerciseHistory.topic)
- [ ] Últimas 5 atividades (união de ExerciseHistory + Conversation)
- [ ] Calcular XP e progresso para próximo nível
- [ ] Calcular streak (dias consecutivos de atividade)

### 11.3 Template (dashboard.html)
- [ ] Header: saudação simples (sem nível — já está no sidebar)
- [ ] Stats row: exercícios, correções, mensagens, streak (em vez de 3 cards genéricos)
- [ ] Gráfico de atividade semanal (CSS bars, zero JS)
- [ ] Barra de progresso do nível (XP / XP necessário)
- [ ] Seção de metas (cards: "5 exercícios esta semana", "Conversar 3x")
- [ ] Feed de últimas atividades (timeline vertical)

### 11.4 Sidebar
- [ ] Remover bloco `.sidebar-user` (nível + username redundante com dashboard)
- [ ] Manter apenas logo + nav + logout

### 11.5 CSS
- [ ] `.activity-chart` — barras proporcionais com tooltip
- [ ] `.progress-bar` — nível atual com fill animado
- [ ] `.goal-card` — metas com checkbox
- [ ] `.activity-feed` — timeline vertical com bullet points
- [ ] Responsivo: empilhar grid em mobile

---

## 🏗️ Ordem Sugerida

| Fase | Tarefas |
|------|---------|
| **1** | Itens 1, 2.1, 2.2, 6 (estrutura + DB + modelos) |
| **2** | Itens 2.3, 2.4, 2.5 (autenticação + views + services) |
| **3** | Itens 3, 7 (frontend web HTML/CSS) |
| **4** | Item 5 (API REST para mobile) |
| **5** | Item 4 (React Native) |
| **6** | Itens 8, 9, 10 (segurança, testes, deploy) |
