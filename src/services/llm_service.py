from typing import List
import os

from groq import Groq
from ..config.settings import settings


class LLMService:
    def __init__(self, api_key: str, model: str):
        self.client = Groq(api_key=api_key)
        self.model = model

    def generate_answer(self, system_prompt: str, user_prompt: str) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.2,
        )
        return completion.choices[0].message.content or ""


llm_service = LLMService(
    api_key=settings.groq_api_key,
    model=settings.llm_model,
)

