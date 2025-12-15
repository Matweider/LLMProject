from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class PracticalApplicator:
    def __init__(self):
        self.client = GigaChatClient("creative")

    def suggest_applications(self, concepts, user_level):
        prompt = PROMPTS["practical_applicator"].format(
            concepts=concepts,
            user_level=user_level
        )

        system_message = "Ты должен вернуть ТОЛЬКО валидный JSON без каких-либо дополнительных комментариев."

        response = self.client.generate_response(prompt, system_message)

        if response is None:
            return {
                "error": "No response from model",
                "real_world_applications": ["Применения временно недоступны"],
                "simple_experiments": ["Эксперименты временно недоступны"],
                "daily_life_connections": ["Связи временно недоступны"],
                "future_directions": ["Направления временно недоступны"]
            }

        parsed = self.client.parse_json_response(response)

        if "error" in parsed:
            return {
                "error": parsed["error"],
                "real_world_applications": ["Применения временно недоступны"],
                "simple_experiments": ["Эксперименты временно недоступны"],
                "daily_life_connections": ["Связи временно недоступны"],
                "future_directions": ["Направления временно недоступны"]
            }

        return parsed