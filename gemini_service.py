import google.generativeai as genai
from config import GEMINI_API_KEY


class GeminiService:

    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    def generate(self, prompt: str):

        response = self.model.generate_content(
            prompt
        )

        return response.text