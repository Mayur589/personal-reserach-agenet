from research_agent.core.config import settings
from google import genai


class LLM:
    def __init__(self):
        self.client = genai.Client(api_key=settings.api_key)

    def generate(self, message):
        response = self.client.interactions.create(
            model=settings.llm_model,
            input=message,
            stream=False,
        )
        return response

    def generate_structured(self, message, message_schema):
        response = self.client.interactions.create(
            model=settings.llm_model,
            input=message,
            stream=False,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema_": message_schema,
            },
        )
        return response

    def close(self):
        self.client.close()
