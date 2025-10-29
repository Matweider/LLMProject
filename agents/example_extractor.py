from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class ExampleExtractor:
    def __init__(self):
        self.client = GigaChatClient("creative")

    def extract_examples(self, text, concepts, user_level):
        truncated_text = text[:1500]

        prompt = PROMPTS["example_extractor"].format(
            text=truncated_text,
            concepts=concepts,
            user_level=user_level
        )

        system_message = "Ты должен вернуть ТОЛЬКО валидный JSON без каких-либо дополнительных комментариев, объяснений или текста."

        response = self.client.generate_response(prompt, system_message)

        if response is None:
            return {
                "error": "No response from model",
                "examples_from_text": ["Не удалось извлечь примеры"],
                "generated_analogies": ["Попробуйте другой текст"],
                "practical_cases": ["Обратитесь к исходному документу"]
            }

        parsed = self.client.parse_json_response(response)

        if "error" in parsed:
            return {
                "error": parsed["error"],
                "examples_from_text": ["Примеры временно недоступны"],
                "generated_analogies": ["Аналогии временно недоступны"],
                "practical_cases": ["Кейсы временно недоступны"]
            }

        return parsed