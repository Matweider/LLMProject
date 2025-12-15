from gigachat_client import GigaChatClient
from config import PROMPTS
import json


class ComplexityEvaluator:
    def __init__(self):
        self.client = GigaChatClient("detailed")

    def evaluate_complexity(self, concepts):
        if isinstance(concepts, dict):
            concepts_str = json.dumps(concepts, ensure_ascii=False, indent=2)
        else:
            concepts_str = str(concepts)

        prompt = PROMPTS["complexity_evaluator"].format(concepts=concepts_str)
        system_message = "Ты - педагог-эксперт по оценке сложности учебных материалов. Анализируй объективно и предоставляй структурированные рекомендации."

        response = self.client.generate_response(prompt, system_message)
        return self.client.parse_json_response(response)