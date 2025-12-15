from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class ConceptAnalyzer:
    def __init__(self):
        self.client = GigaChatClient("fast")

    def extract_concepts(self, text):
        truncated_text = text[:4000]

        prompt = PROMPTS["concept_extractor"].format(text=truncated_text)

        system_message = "Ты - эксперт по анализу научных текстов. Твоя задача - точно извлекать ключевую информацию и возвращать её в строго заданном JSON формате. ОБЯЗАТЕЛЬНО включай ключ 'methods' даже если методы не очевидны."

        response = self.client.generate_response(prompt, system_message)
        parsed = self.client.parse_json_response(response)

        if "error" in parsed:
            return {
                "error": parsed["error"],
                "concepts": ["Не удалось извлечь концепции"],
                "methods": ["Анализ методов не удался"],
                "results": [],
                "key_terms": [],
                "summary": "Не удалось проанализировать текст"
            }

        if "methods" not in parsed:
            parsed["methods"] = ["Методы не указаны явно в тексте"]

        if not isinstance(parsed.get("methods"), list):
            parsed["methods"] = [str(parsed.get("methods", "Методы не определены"))]

        return parsed