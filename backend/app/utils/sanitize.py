import re
import bleach
from flask import current_app


def sanitize_llm_output(text: str) -> str:
    if not text:
        return ''
    cleaned = bleach.clean(text, tags=[], strip=True)
    cleaned = re.sub(r'\n{3,}', '\n\n', cleaned)
    return cleaned.strip()


def strip_html(text: str) -> str:
    if not text:
        return ''
    return bleach.clean(text, tags=[], strip=True).strip()
