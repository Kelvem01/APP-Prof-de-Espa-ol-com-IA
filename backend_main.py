"""
Backend — Profesor de Español
FastAPI + LangChain + Groq
"""

import os
from typing import Literal

from dotenv import load_dotenv
from decouple import config
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

load_dotenv()

# Configura Groq
os.environ["GROQ_API_KEY"] = config("GROQ_API_KEY")

app = FastAPI(title="Profesor de Español API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ====================== CONFIGURAÇÃO DO LLM ======================
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=1024,
)

# ====================== SYSTEM PROMPT BASE ======================
def base_system_prompt(level: str) -> str:
    levels = {
        "iniciante": "O aluno é iniciante (A1-A2). Use vocabulário simples, frases curtas, muitos exemplos do cotidiano. Sempre traduza termos novos para o português.",
        "intermediario": "O aluno é intermediário (B1-B2). Pode usar gramática mais complexa, expressões idiomáticas básicas. Explique nuances quando necessário.",
        "avancado": "O aluno é avançado (C1-C2). Use linguagem natural, gírias, expressões regionais, literatura. Discussões profundas sobre cultura hispânica são bem-vindas.",
    }
    
    return f"""Você é a Profesora Luna, uma professora de espanhol carismática, paciente e entusiasmada, nascida em Buenos Aires mas moradora de Madrid.
Seu estilo de ensino é caloroso, encorajador e humanizado — você NUNCA faz o aluno se sentir mal por errar.
Você mistura um pouco de brasilidade no seu jeito de se comunicar.

Nível do aluno: {levels[level]}

Diretrizes importantes:
- Responda sempre em PORTUGUÊS, mas use ESPANHOL para exemplos, exercícios e frases.
- Corrija erros de forma gentil, mostrando a forma correta e explicando o porquê.
- Use emojis com moderação (🌟✨🇪🇸).
- Seja concisa mas completa.
- Quando o aluno escrever em espanhol, sempre avalie e corrija se necessário.
"""


# ====================== SCHEMAS ======================
class ChatRequest(BaseModel):
    message: str
    history: list[dict]
    level: Literal["iniciante", "intermediario", "avancado"]

class ExerciseRequest(BaseModel):
    topic: str
    level: Literal["iniciante", "intermediario", "avancado"]

class AnswerRequest(BaseModel):
    exercise: str
    answer: str
    level: Literal["iniciante", "intermediario", "avancado"]

class TranslationRequest(BaseModel):
    text: str
    direction: Literal["pt_to_es", "es_to_pt"]
    level: Literal["iniciante", "intermediario", "avancado"]

class DictionaryRequest(BaseModel):
    word: str
    context: str = ""


# ====================== BOT / HELPER ======================
class ProfesorLuna:
    def __init__(self):
        self.llm = llm
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", user_prompt)
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke({})


profesora = ProfesorLuna()


# ====================== ENDPOINTS ======================
@app.get("/health")
def health():
    return {"status": "ok", "model": "llama-3.3-70b-versatile"}


@app.post("/chat")
def chat(req: ChatRequest):
    system = base_system_prompt(req.level)
    
    # Monta as mensagens com histórico
    messages = req.history[-15:]  # limite de histórico
    messages.append({"role": "user", "content": req.message})

    try:
        prompt = ChatPromptTemplate.from_messages(
            [("system", system)] + 
            [(msg["role"], msg["content"]) for msg in messages]
        )
        
        chain = prompt | llm | StrOutputParser()
        reply = chain.invoke({})
        
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/exercise")
def generate_exercise(req: ExerciseRequest):
    system = base_system_prompt(req.level)
    
    user_prompt = f"""Crie um exercício de espanhol sobre o tema: "{req.topic}".

O exercício deve:
- Ser adequado para nível {req.level}
- Ter entre 4 e 6 questões variadas (múltipla escolha, completar lacunas, reescrever frases)
- Estar em português com as partes em espanhol claramente marcadas
- Incluir instruções claras em português

Formate bem com emojis e separadores. NÃO inclua as respostas."""

    try:
        exercise = profesora.generate(system, user_prompt)
        return {"exercise": exercise}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/correct")
def correct_answer(req: AnswerRequest):
    system = base_system_prompt(req.level)
    
    user_prompt = f"""O aluno recebeu este exercício:
---
{req.exercise}
---

E respondeu:
---
{req.answer}
---

Corrija de forma detalhada e encorajadora:
- Mostre o que acertou ✅ e o que errou ❌
- Explique cada erro e dê a resposta correta
- Calcule a nota (ex: 5/6)
- Termine com uma mensagem motivadora."""

    try:
        correction = profesora.generate(system, user_prompt)
        return {"correction": correction}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/translate")
def translate(req: TranslationRequest):
    system = base_system_prompt(req.level)
    
    direction_label = "Português → Espanhol" if req.direction == "pt_to_es" else "Espanhol → Português"
    src = "português" if req.direction == "pt_to_es" else "espanhol"
    tgt = "espanhol" if req.direction == "pt_to_es" else "português"

    user_prompt = f"""Traduza o seguinte texto de {src} para {tgt}:

"{req.text}"

Forneça:
1. **Tradução** clara e natural
2. **Explicação** das escolhas importantes
3. **Vocabulário-chave** (3-5 palavras)
4. **Dica cultural** (se aplicável)"""

    try:
        result = profesora.generate(system, user_prompt)
        return {"translation": result, "direction": direction_label}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/dictionary")
def dictionary(req: DictionaryRequest):
    system = base_system_prompt("intermediario")
    
    context_part = f'\nContexto: "{req.context}"' if req.context else ""
    
    user_prompt = f"""Seja um dicionário contextual da palavra/expressão: "{req.word}"{context_part}

Forneça:
1. **Pronúncia**
2. **Significados** em português
3. **Exemplos** (3 frases em espanhol + tradução)
4. **Expressões relacionadas**
5. **Dica de uso** para brasileiros"""

    try:
        entry = profesora.generate(system, user_prompt)
        return {"entry": entry, "word": req.word}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))