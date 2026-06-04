# app/services/llm_service.py

import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class LLMService:
    def __init__(self, model: str = "openai/gpt-4o-mini", temperature: float = 0.3):
        self.model = model
        self.temperature = temperature

        api_key = os.getenv("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENROUTER_API_KEY not found. Please enter your API key."
            )

        self.client = OpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url=os.getenv(
                "OPENROUTER_BASE_URL",
                "https://openrouter.ai/api/v1"
            )
        )

    def generate(self, prompt: str, max_retries: int = 2) -> str:
        """
        Generate response from OpenRouter with retry logic.
        """

        for attempt in range(max_retries + 1):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a precise and intelligent AI assistant."},
                        {"role": "user", "content": prompt},
                    ],
                    temperature=self.temperature,
                    extra_headers={
                        "HTTP-Referer": "http://localhost",
                        "X-Title": "AI Research Agent",
                        "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",  # ✅ CRITICAL
                    },
                )

                return response.choices[0].message.content

            except Exception as e:

                if attempt == max_retries:
                    raise Exception(str(e))

                print(f"[LLM ERROR] Attempt {attempt+1}: {e}")
                time.sleep(1)

        
        raise Exception(
            "OpenRouter request failed. Please check your API key, credits, or model."
        )