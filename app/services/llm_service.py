from openai import OpenAI
from app.core.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class LLMService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = "gpt-4o-mini"  # cost-effective, fast
        self.temperature = 0.2

    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """
        Generate AI response using centralized LLM service
        """
        try:
            logger.info("Sending request to LLM")

            response = self.client.chat.completions.create(
                model=self.model,
                temperature=self.temperature,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )

            return response.choices[0].message.content

        except Exception as e:
            logger.error(f"LLM error: {str(e)}")
            return "Sorry, I am unable to process your request right now."


llm_service = LLMService()
