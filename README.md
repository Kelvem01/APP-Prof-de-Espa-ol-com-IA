
# Profesora Luna 🇪🇸🌙
=======
# 🌙 Profesora Luna — App de Espanhol com IA


Aplicativo de ensino de espanhol com **professor virtual humanizado** (IA via Groq/Llama), construído com **Flask + HTML/CSS + React Native (Expo)** seguindo o padrão **MVC**.

---

## Funcionalidades

- 💬 **Chat** — Conversa natural com a Profesora Luna, com memória da sessão
- ✏️ **Exercícios** — Geração e correção automática por tema e nível
- 🔄 **Tradução** — PT↔ES com explicação de escolhas e vocabulário-chave
- 📖 **Dicionário** — Ficha completa com pronúncia, exemplos e dicas culturais
- 🎓 **3 níveis** — Iniciante, Intermediário e Avançado
- 🔐 **Autenticação** — Login/registro com sessão (web) e JWT (mobile)
- 📱 **Mobile** — App React Native (Expo) conectado à mesma API

---

## Estrutura do Projeto

```
profesora-luna/
├── run.py                     # ← Entry point único (inicia o servidor)
├── .env                       # GROQ_API_KEY
│
├── backend/                   # API Flask (MVC)
│   ├── app/
│   │   ├── __init__.py        # Factory + extensões (SQLAlchemy, Login, Limiter, CORS)
│   │   ├── config.py          # Configurações (DB, JWT, rate limit, CORS)
│   │   ├── models/            # SQLAlchemy models (User, Conversation, ExerciseHistory)
│   │   ├── views/             # Blueprints (auth, chat, exercise, translate, dictionary, api)
│   │   ├── services/          # Regras de negócio (AuthService, LLMService)
│   │   ├── utils/             # JWT, sanitize
│   │   ├── templates/         # Jinja2 (login, dashboard, chat, etc.)
│   │   ├── static/css/        # style.css completo
│   │   └── middleware.py      # Security headers (CSP, HSTS, etc.)
│   ├── migrations/            # Flask-Migrate
│   ├── tests/                 # pytest (76 testes)
│   ├── requirements.txt
│   └── run.py
│
├── mobile/                    # React Native (Expo)
│   ├── src/
│   │   ├── screens/           # 8 telas (Login, Dashboard, Chat, etc.)
│   │   ├── components/        # MessageBubble, LevelBadge, LoadingSpinner
│   │   ├── navigation/        # Stack + BottomTab navigator
│   │   └── api/               # Cliente Axios
│   ├── App.js
│   └── package.json
│
└── TODO.md                    # Roadmap completo
```

---

## Como Rodar

### Pré-requisitos

- Python 3.12+
- Node.js 18+ (para mobile)
- Expo CLI (para mobile)
- Uma chave da API Groq ([groq.com](https://groq.com))

### 1. Configurar ambiente

```bash
# Clonar o repositório
git clone <url>
cd profesora-luna

# Criar ambiente virtual Python
python -m venv prof_env
# Linux/Mac: source prof_env/bin/activate
# Windows: .\prof_env\Scripts\activate

# Instalar dependências do backend
pip install -r backend/requirements.txt

# Configurar chave da API
# Edite o arquivo .env e cole sua GROQ_API_KEY
```

### 2. Iniciar o servidor

```bash
# Pelo entry point único (raiz do projeto):
python run.py

# Ou diretamente pelo backend:
python backend/run.py

# O servidor inicia em http://localhost:8000
```

### 3. Acessar

- **Web**: Abra http://localhost:8000 no navegador
- **API**: Endpoints em http://localhost:8000/api/
- **Health check**: http://localhost:8000/health

### 4. Mobile (React Native)

```bash
cd mobile
npm install
npx expo start
```

Escaneie o QR Code com o app Expo Go ou pressione `a` para emulador Android.

> ⚠️ O mobile se conecta ao backend em `http://10.0.2.2:8000` (Android emulator). Ajuste em `mobile/src/api/client.js` para seu IP local se necessário.

---

## Endpoints da API

| Método | Endpoint | Auth | Descrição |
|--------|----------|------|-----------|
| GET | `/health` | — | Health check |
| GET | `/api/health` | — | Health check (JSON) |
| POST | `/api/auth/register` | — | Registrar usuário |
| POST | `/api/auth/login` | — | Login (retorna JWT + cookie) |
| GET | `/api/auth/me` | JWT/Session | Dados do usuário logado |
| POST | `/api/auth/logout` | JWT/Session | Logout |
| POST | `/api/chat` | JWT/Session | Conversar com Luna |
| POST | `/api/exercise` | JWT/Session | Gerar exercício |
| POST | `/api/correct` | JWT/Session | Corrigir respostas |
| POST | `/api/translate` | JWT/Session | Traduzir texto |
| POST | `/api/dictionary` | JWT/Session | Busca no dicionário |
| PUT | `/api/user/level` | JWT/Session | Alterar nível |

### Autenticação

- **Web**: Sessão via cookie (Flask-Login)
- **Mobile/API**: `Authorization: Bearer <jwt_token>` (retornado no login)

---

## Testes

```bash
cd backend
# Rodar todos os testes:
python -m pytest tests/ -v

# Com cobertura:
python -m pytest tests/ --cov=app --cov-report=term
```

76 testes divididos em:
- `test_auth_service.py` — Testes unitários do AuthService (16)
- `test_auth_api.py` — Testes de integração de autenticação (12)
- `test_api_endpoints.py` — Testes dos endpoints com LLM mockado (22)
- `test_security.py` — Testes de segurança (JWT, headers, sanitize) (19)
- `test_web.py` — Testes de renderização das páginas web (7)

---

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Backend | Flask 3.1, SQLAlchemy, Flask-Login, Flask-Limiter |
| LLM | Groq (llama-3.3-70b-versatile) via LangChain |
| Frontend Web | Jinja2 templates + CSS customizado |
| Frontend Mobile | React Native (Expo) |
| Auth | bcrypt + JWT (PyJWT) + Flask-Login |
| DB | SQLite (dev) / PostgreSQL (prod) |
| Testes | pytest + pytest-cov (~77% cobertura) |

---

## Design System

| Elemento | Valor |
|----------|-------|
| Cor primária | `#8b2635` (bordô) |
| Cor de destaque | `#f5d5a0` (dourado) |
| Fundo | `#fdf6ec` (creme) |
| Tipografia | Playfair Display (títulos) + Lato (corpo) |

---

## Licença

MIT
