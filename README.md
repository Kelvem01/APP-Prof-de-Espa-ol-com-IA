<<<<<<< HEAD
# 🌙 Profesora Luna — App de Espanhol com IA

Aplicativo de ensino de espanhol com professor virtual humanizado, construído com **FastAPI** (backend) + **Streamlit** (frontend) + **Claude (Anthropic)**.

---

## 📁 Estrutura do Projeto

```
profesor/
├── backend/
│   ├── main.py              ← API FastAPI com todos os endpoints
│   ├── requirements.txt
│   └── .env.example         ← Copie para .env com sua chave
│
└── frontend/
    ├── app.py               ← Interface Streamlit
    └── requirements.txt
```

---

## 🚀 Como Rodar

### 1. Configure a chave da API

```bash
cd backend
cp .env
# Edite .env e cole sua ANTHROPIC_API_KEY
```

### 2. Instale as dependências e inicie o backend

```bash
cd backend
pip install -r requirements.txt
uvicorn backend_main:app --reload --host 127.0.0.1 --port 8000
```

O backend estará disponível em: http://localhost:8000  
Documentação automática: http://localhost:8000/docs

### 3. Em outro terminal, inicie o frontend

```bash
cd frontend
pip install -r requirements.txt
streamlit run frontend_app.py
```

O app estará em: http://localhost:8501

---

## 🔌 Endpoints da API

| Método | Endpoint      | Descrição                          |
|--------|---------------|------------------------------------|
| GET    | `/health`     | Verifica se o servidor está no ar  |
| POST   | `/chat`       | Conversa com a Profesora Luna      |
| POST   | `/exercise`   | Gera exercício por tema e nível    |
| POST   | `/correct`    | Corrige respostas do exercício     |
| POST   | `/translate`  | Traduz com explicação detalhada    |
| POST   | `/dictionary` | Busca contextual no dicionário     |

---

## ✨ Funcionalidades

- 💬 **Chat** — Conversa natural com a Profesora Luna, com memória da sessão
- ✏️ **Exercícios** — Geração e correção automática por tema e nível
- 🔄 **Tradução** — PT↔ES com explicação de escolhas e vocabulário-chave
- 📖 **Dicionário** — Ficha completa com pronúncia, exemplos e dicas culturais
- 🎓 **3 níveis** — Iniciante, Intermediário e Avançado

---

## 🏗️ Arquitetura

```
[Streamlit Frontend :8501]
        │
        │  HTTP POST (JSON)
        ▼
[FastAPI Backend :8000]
        │
        │  Anthropic SDK
        ▼
[Claude llama-3.3-70b-versatile]
```
=======
# APP-Prof-de-Espa-ol-com-IA
Profesor Luna — Professor de Espanhol com IA 🇪🇸✨
>>>>>>> 07cf6e677c4d12f5f4e2e7260429f1fde94717c0
