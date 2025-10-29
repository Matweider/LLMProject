from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class MethodAnalyzer:
    def __init__(self):
        self.client = GigaChatClient("detailed")

    def analyze_methodology(self, text, user_level):
        truncated_text = text[:2000]

        prompt = PROMPTS["method_analyzer"].format(
            text=truncated_text,
            user_level=user_level
        )

        system_message = "Ты должен вернуть ТОЛЬКО валидный JSON без каких-либо дополнительных комментариев. ОБЯЗАТЕЛЬНО включай ключ 'research_methods' даже если методы не очевидны."

        response = self.client.generate_response(prompt, system_message)

        if response is None:
            return {
                "error": "No response from model",
                "research_methods": [
                    {
                        "method": "Анализ не удался",
                        "description": "Попробуйте загрузить другой документ",
                        "reliability": "неизвестно",
                        "alternatives": ["Обратитесь к эксперту"]
                    }
                ],
                "methodology_score": 0
            }

        parsed = self.client.parse_json_response(response)

        if "error" in parsed:
            return {
                "error": parsed["error"],
                "research_methods": [
                    {
                        "method": "Временная ошибка",
                        "description": "Система временно недоступна",
                        "reliability": "неизвестно",
                        "alternatives": ["Попробуйте позже"]
                    }
                ],
                "methodology_score": 0
            }

        if "research_methods" not in parsed:
            parsed["research_methods"] = [
                {
                    "method": "Методы не обнаружены",
                    "description": "В тексте не найдено явного описания методов исследования",
                    "reliability": "неизвестно",
                    "alternatives": ["Обратитесь к исходному тексту"]
                }
            ]

        return parsed