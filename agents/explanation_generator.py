from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class ExplanationGenerator:
    def __init__(self):
        self.client = GigaChatClient("creative")

    def generate_explanation(self, concepts, complexity, user_level, focus_areas="все основные аспекты"):
        if isinstance(concepts, dict):
            concepts_str = json.dumps(concepts, ensure_ascii=False, indent=2)
        else:
            concepts_str = str(concepts)

        if isinstance(complexity, dict):
            complexity_str = json.dumps(complexity, ensure_ascii=False, indent=2)
        else:
            complexity_str = str(complexity)

        prompt = PROMPTS["explanation_generator"].format(
            user_level=user_level,
            concepts=concepts_str,
            complexity=complexity_str,
            focus_areas=focus_areas
        )

        system_message = f"Ты - опытный преподаватель, который умеет объяснять сложные концепции для уровня {user_level}. Используй понятный язык, аналогии и примеры."

        response = self.client.generate_response(prompt, system_message)
        return response