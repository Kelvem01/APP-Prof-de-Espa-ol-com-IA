import os
from decouple import config
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = config("GROQ_API_KEY")

_llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=1024,
)


def _base_system_prompt(level: str) -> str:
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


class LLMService:

    @staticmethod
    def _generate(system_prompt: str, user_prompt: str) -> str:
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", user_prompt),
        ])
        chain = prompt | _llm | StrOutputParser()
        return chain.invoke({})

    @staticmethod
    def chat(message: str, history: list[dict], level: str) -> str:
        system = _base_system_prompt(level)
        messages = history[-15:]
        messages.append({"role": "user", "content": message})

        prompt = ChatPromptTemplate.from_messages(
            [("system", system)] +
            [(msg["role"], msg["content"]) for msg in messages]
        )
        chain = prompt | _llm | StrOutputParser()
        return chain.invoke({})

    @staticmethod
    def generate_exercise(topic: str, level: str) -> str:
        system = _base_system_prompt(level)
        user_prompt = f"""Crie um exercício de espanhol sobre o tema: "{topic}".

O exercício deve:
- Ser adequado para nível {level}
- Ter entre 4 e 6 questões variadas (múltipla escolha, completar lacunas, reescrever frases)
- Estar em português com as partes em espanhol claramente marcadas
- Incluir instruções claras em português

Formate bem com emojis e separadores. NÃO inclua as respostas."""
        return LLMService._generate(system, user_prompt)

    @staticmethod
    def correct_exercise(exercise: str, answer: str, level: str) -> str:
        system = _base_system_prompt(level)
        user_prompt = f"""O aluno recebeu este exercício:
---
{exercise}
---

E respondeu:
---
{answer}
---

Corrija de forma detalhada e encorajadora:
- Mostre o que acertou ✅ e o que errou ❌
- Explique cada erro e dê a resposta correta
- Calcule a nota (ex: 5/6)
- Termine com uma mensagem motivadora."""
        return LLMService._generate(system, user_prompt)

    @staticmethod
    def translate(text: str, direction: str, level: str) -> dict:
        system = _base_system_prompt(level)
        direction_label = "Português → Espanhol" if direction == "pt_to_es" else "Espanhol → Português"
        src = "português" if direction == "pt_to_es" else "espanhol"
        tgt = "espanhol" if direction == "pt_to_es" else "português"

        user_prompt = f"""Traduza o seguinte texto de {src} para {tgt}:

"{text}"

Forneça:
1. **Tradução** clara e natural
2. **Explicação** das escolhas importantes
3. **Vocabulário-chave** (3-5 palavras)
4. **Dica cultural** (se aplicável)"""

        translation = LLMService._generate(system, user_prompt)
        return {"translation": translation, "direction": direction_label}

    @staticmethod
    def dictionary(word: str, context: str = "") -> dict:
        system = _base_system_prompt("intermediario")
        context_part = f'\nContexto: "{context}"' if context else ""

        user_prompt = f"""Seja um dicionário contextual da palavra/expressão: "{word}"{context_part}

Forneça:
1. **Pronúncia**
2. **Significados** em português
3. **Exemplos** (3 frases em espanhol + tradução)
4. **Expressões relacionadas**
5. **Dica de uso** para brasileiros"""

        entry = LLMService._generate(system, user_prompt)
        return {"entry": entry, "word": word}
