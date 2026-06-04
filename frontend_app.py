"""
Frontend — Profesora Luna 🇪🇸
Streamlit App — conecta ao backend FastAPI
"""

import requests
import streamlit as st

# ─────────────────────────────────────────
# Configuração da página
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Profesora Luna",
    page_icon="🇪🇸",
    layout="wide",
    initial_sidebar_state="expanded",
)

BACKEND_URL = "http://localhost:8000"

# ─────────────────────────────────────────
# CSS customizado — estética warm & editorial
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Lato:wght@300;400;700&display=swap');

/* Base */
html, body, [class*="css"] {
    font-family: 'Lato', sans-serif;
}

/* Fundo principal */
.stApp {
    background: linear-gradient(135deg, #fdf6ec 0%, #fef9f2 60%, #f5ece0 100%);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #8b2635 0%, #6b1d2a 100%);
    border-right: none;
}
[data-testid="stSidebar"] * {
    color: #fdf6ec !important;
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stRadio label {
    color: #f5d5a0 !important;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    font-size: 0.75rem;
}

/* Título principal */
.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    font-weight: 700;
    color: #8b2635;
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin-bottom: 0.2rem;
}
.main-subtitle {
    font-family: 'Lato', sans-serif;
    font-size: 1rem;
    color: #a07050;
    font-weight: 300;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

/* Cards */
.luna-card {
    background: rgba(255,255,255,0.75);
    border-radius: 16px;
    padding: 1.5rem 1.8rem;
    border: 1px solid rgba(139,38,53,0.1);
    box-shadow: 0 4px 24px rgba(139,38,53,0.06);
    margin-bottom: 1rem;
    backdrop-filter: blur(8px);
}

/* Mensagens do chat */
.msg-luna {
    background: linear-gradient(135deg, #8b2635, #c0453a);
    color: white;
    border-radius: 18px 18px 18px 4px;
    padding: 1rem 1.4rem;
    margin: 0.5rem 0;
    max-width: 85%;
    box-shadow: 0 3px 12px rgba(139,38,53,0.2);
    line-height: 1.6;
}
.msg-user {
    background: rgba(255,255,255,0.9);
    color: #3d2010;
    border-radius: 18px 18px 4px 18px;
    padding: 1rem 1.4rem;
    margin: 0.5rem 0 0.5rem auto;
    max-width: 85%;
    border: 1px solid rgba(139,38,53,0.15);
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    line-height: 1.6;
}
.msg-wrapper-luna { display: flex; justify-content: flex-start; margin: 0.4rem 0; }
.msg-wrapper-user { display: flex; justify-content: flex-end; margin: 0.4rem 0; }

/* Avatar */
.avatar-luna {
    width: 36px; height: 36px;
    background: linear-gradient(135deg, #f5d5a0, #e8b870);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.2rem;
    margin-right: 0.6rem;
    flex-shrink: 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

/* Resultado de tradução / dicionário */
.result-box {
    background: linear-gradient(135deg, #fff8f0, #fff3e8);
    border-left: 4px solid #8b2635;
    border-radius: 0 12px 12px 0;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
    line-height: 1.7;
}

/* Botões */
.stButton > button {
    background: linear-gradient(135deg, #8b2635, #c0453a) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.5rem 1.5rem !important;
    font-family: 'Lato', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 3px 12px rgba(139,38,53,0.25) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(139,38,53,0.35) !important;
}

/* Inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    border-radius: 10px !important;
    border: 1.5px solid rgba(139,38,53,0.2) !important;
    background: rgba(255,255,255,0.9) !important;
    font-family: 'Lato', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #8b2635 !important;
    box-shadow: 0 0 0 3px rgba(139,38,53,0.1) !important;
}

/* Selectbox na sidebar */
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: rgba(255,255,255,0.15) !important;
    border-color: rgba(255,255,255,0.3) !important;
    color: white !important;
    border-radius: 8px !important;
}

/* Badge de nível */
.badge {
    display: inline-block;
    padding: 0.2rem 0.8rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.badge-iniciante { background: #d4edda; color: #155724; }
.badge-intermediario { background: #fff3cd; color: #856404; }
.badge-avancado { background: #f8d7da; color: #721c24; }

/* Divider estilizado */
.fancy-divider {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, rgba(139,38,53,0.3), transparent);
    margin: 1.5rem 0;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: transparent !important;
}
.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.6) !important;
    border-radius: 10px 10px 0 0 !important;
    border: 1px solid rgba(139,38,53,0.15) !important;
    color: #8b2635 !important;
    font-family: 'Lato', sans-serif !important;
    font-weight: 700 !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #8b2635, #c0453a) !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
# Estado da sessão
# ─────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "level" not in st.session_state:
    st.session_state.level = "iniciante"
if "exercise_content" not in st.session_state:
    st.session_state.exercise_content = ""
if "correction_content" not in st.session_state:
    st.session_state.correction_content = ""


# ─────────────────────────────────────────
# Funções de chamada à API
# ─────────────────────────────────────────
def api_post(endpoint: str, payload: dict) -> dict | None:
    try:
        r = requests.post(f"{BACKEND_URL}{endpoint}", json=payload, timeout=60)
        r.raise_for_status()
        return r.json()
    except requests.ConnectionError:
        st.error("❌ Não foi possível conectar ao backend. Certifique-se que o servidor está rodando em localhost:8000")
        return None
    except requests.HTTPError as e:
        st.error(f"❌ Erro do servidor: {e}")
        return None
    except Exception as e:
        st.error(f"❌ Erro inesperado: {e}")
        return None


def render_message(role: str, content: str):
    if role == "assistant":
        st.markdown(f"""
        <div class="msg-wrapper-luna">
            <div class="avatar-luna">🌙</div>
            <div class="msg-luna">{content}</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-wrapper-user">
            <div class="msg-user">{content}</div>
        </div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌙 Profesora Luna")
    st.markdown("*Tu guía al mundo hispánico*")
    st.markdown("---")

    level_map = {
        "🌱 Iniciante (A1-A2)": "iniciante",
        "📚 Intermediário (B1-B2)": "intermediario",
        "🎓 Avançado (C1-C2)": "avancado",
    }
    selected_label = st.selectbox("Seu nível", list(level_map.keys()))
    st.session_state.level = level_map[selected_label]

    badge_class = f"badge-{st.session_state.level}"
    st.markdown(f'<span class="badge {badge_class}">{st.session_state.level}</span>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Sobre a Profesora Luna**")
    st.markdown("""
    Nascida no Brasil BR  
    Moradora de Madrid 🇪🇸  
    Apaixonada por ensinar e pela cultura brasileira 🇧🇷  
    """)

    st.markdown("---")
    if st.button("🗑️ Limpar conversa"):
        st.session_state.chat_history = []
        st.rerun()


# ─────────────────────────────────────────
# Cabeçalho
# ─────────────────────────────────────────
st.markdown('<div class="main-title">Profesora Luna</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Sua professora de espanhol com IA</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────
# Abas
# ─────────────────────────────────────────
tab_chat, tab_exercise, tab_translate, tab_dict = st.tabs([
    "💬 Chat com Luna",
    "✏️ Exercícios",
    "🔄 Tradução",
    "📖 Dicionário",
])


# ═══════════════════════════════════════
# ABA 1 — CHAT
# ═══════════════════════════════════════
with tab_chat:
    st.markdown('<div class="luna-card">', unsafe_allow_html=True)

    # Mensagem de boas-vindas
    if not st.session_state.chat_history:
        welcome = "¡Hola! Soy la Profesora Luna 🌙✨ Estou aqui para te ajudar a dominar o espanhol! Pode me fazer perguntas, pedir para praticar conversação, tirar dúvidas de gramática... o que você quiser! ¿Por dónde empezamos? 🇪🇸"
        st.session_state.chat_history.append({"role": "assistant", "content": welcome})

    # Exibe histórico
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.chat_history:
            render_message(msg["role"], msg["content"])

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)

    # Input
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_input = st.text_input(
            "Mensagem",
            placeholder="Escreva em português ou tente em espanhol... 😊",
            label_visibility="collapsed",
            key="chat_input",
        )
    with col_btn:
        send = st.button("Enviar →", use_container_width=True)

    if send and user_input.strip():
        # Adiciona mensagem do usuário
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        # Monta histórico sem a mensagem de boas-vindas para a API
        api_history = [
            m for m in st.session_state.chat_history[:-1]
            if not (m["role"] == "assistant" and "Profesora Luna" in m["content"] and len(st.session_state.chat_history) <= 2)
        ]

        with st.spinner("Luna está pensando... 💭"):
            result = api_post("/chat", {
                "message": user_input,
                "history": api_history,
                "level": st.session_state.level,
            })

        if result:
            st.session_state.chat_history.append({"role": "assistant", "content": result["reply"]})

        st.rerun()


# ═══════════════════════════════════════
# ABA 2 — EXERCÍCIOS
# ═══════════════════════════════════════
with tab_exercise:
    st.markdown("### ✏️ Gerador de Exercícios")
    st.markdown("Escolha um tema e a Luna cria um exercício personalizado para você!")

    col1, col2 = st.columns([3, 1])
    with col1:
        topics_suggestions = [
            "Verbos no presente (ser/estar)",
            "Vocabulário de viagem",
            "Presente do subjuntivo",
            "Expressões idiomáticas",
            "Números e datas",
            "Comida e restaurante",
            "Passado (pretérito indefinido)",
            "Corpo humano e saúde",
        ]
        topic_choice = st.selectbox("Tema sugerido", topics_suggestions)
        custom_topic = st.text_input("Ou escreva seu próprio tema:", placeholder="ex: Animais, Tecnologia, Família...")
        topic = custom_topic.strip() if custom_topic.strip() else topic_choice

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        gen_btn = st.button("Gerar Exercício 🎲", use_container_width=True)

    if gen_btn:
        with st.spinner("Luna está preparando seu exercício... 📝"):
            result = api_post("/exercise", {"topic": topic, "level": st.session_state.level})
        if result:
            st.session_state.exercise_content = result["exercise"]
            st.session_state.correction_content = ""

    if st.session_state.exercise_content:
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown(st.session_state.exercise_content)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("#### 📬 Envie suas respostas para correção")
        answers = st.text_area(
            "Suas respostas:",
            placeholder="Escreva suas respostas aqui, numeradas. Ex:\n1. Soy estudiante\n2. Ella está cansada...",
            height=150,
        )
        if st.button("Corrigir ✅") and answers.strip():
            with st.spinner("Luna está corrigindo... 🔍"):
                result = api_post("/correct", {
                    "exercise": st.session_state.exercise_content,
                    "answer": answers,
                    "level": st.session_state.level,
                })
            if result:
                st.session_state.correction_content = result["correction"]

    if st.session_state.correction_content:
        st.markdown("#### 📊 Correção da Profesora Luna")
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown(st.session_state.correction_content)
        st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════
# ABA 3 — TRADUÇÃO
# ═══════════════════════════════════════
with tab_translate:
    st.markdown("### 🔄 Tradução com Explicação")
    st.markdown("Não apenas traduz — a Luna explica o **porquê** de cada escolha!")

    direction = st.radio(
        "Direção da tradução:",
        ["🇧🇷 Português → Espanhol 🇪🇸", "🇪🇸 Espanhol → Português 🇧🇷"],
        horizontal=True,
    )
    dir_key = "pt_to_es" if "Português" in direction.split("→")[0] else "es_to_pt"

    text_to_translate = st.text_area(
        "Texto para traduzir:",
        placeholder="Digite o texto aqui...",
        height=120,
    )

    if st.button("Traduzir e Explicar 🔄") and text_to_translate.strip():
        with st.spinner("Luna está traduzindo com carinho... 💫"):
            result = api_post("/translate", {
                "text": text_to_translate,
                "direction": dir_key,
                "level": st.session_state.level,
            })
        if result:
            st.markdown(f"**{result['direction']}**")
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.markdown(result["translation"])
            st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════
# ABA 4 — DICIONÁRIO
# ═══════════════════════════════════════
with tab_dict:
    st.markdown("### 📖 Dicionário Contextual")
    st.markdown("Busque qualquer palavra em espanhol e receba uma ficha completa!")

    col_word, col_ctx = st.columns([2, 3])
    with col_word:
        word = st.text_input("Palavra em espanhol:", placeholder="ex: quedar, madrugada, añoranza...")
    with col_ctx:
        context = st.text_input("Contexto (opcional):", placeholder="ex: 'Me quedé en casa' — para busca mais precisa")

    if st.button("Buscar no Dicionário 📖") and word.strip():
        with st.spinner(f"Luna está buscando '{word}'... 🔎"):
            result = api_post("/dictionary", {"word": word.strip(), "context": context.strip()})
        if result:
            st.markdown(f"## 📌 {result['word']}")
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.markdown(result["entry"])
            st.markdown("</div>", unsafe_allow_html=True)
