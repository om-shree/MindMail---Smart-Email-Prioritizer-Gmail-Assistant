import google.generativeai as genai
from core.config import GEMINI_API_KEY, GEMINI_MODEL, MAX_OUTPUT_TOKENS, TEMPERATURE

class AIProvider:
    def __init__(self, model: str = GEMINI_MODEL):
        self.api_key = GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("❌ GEMINI_API_KEY not set in .env file")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model)

    def generate(self, prompt: str, max_tokens: int = 256) -> str:
        """
        Generate a response from Google Gemini.
        """
        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": TEMPERATURE,
                    "max_output_tokens": MAX_OUTPUT_TOKENS,
                }
            )
            return response.text.strip()
        except Exception as e:
            return f"[Gemini generation error: {e}]"
