import json
import re
from langchain_community.chat_models.gigachat import GigaChat
from langchain.schema import HumanMessage, SystemMessage
from config import GIGACHAT_CREDENTIALS, GIGACHAT_SCOPE, MODEL_CONFIGS


class GigaChatClient:
    def __init__(self, model_type="fast"):
        self.model = GigaChat(
            credentials=GIGACHAT_CREDENTIALS,
            scope=GIGACHAT_SCOPE,
            temperature=MODEL_CONFIGS[model_type]["temperature"],
            max_tokens=MODEL_CONFIGS[model_type]["max_tokens"],
            verify_ssl_certs=False,
            profanity_check=False
        )
        self.model_type = model_type

    def generate_response(self, prompt, system_message=None):
        try:
            messages = []

            if system_message:
                messages.append(SystemMessage(content=system_message))

            messages.append(HumanMessage(content=prompt))

            response = self.model.invoke(messages)
            return response.content

        except Exception as e:
            print(f"Error in GigaChat ({self.model_type}): {e}")
            return None

    def parse_json_response(self, response_text):
        if not response_text:
            return {"error": "Empty response"}

        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            pass

        try:
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                return json.loads(json_str)
        except json.JSONDecodeError:
            pass

        try:
            cleaned_text = response_text.strip()
            if cleaned_text.startswith('JSON:') or cleaned_text.startswith('json:'):
                cleaned_text = cleaned_text[5:].strip()

            cleaned_text = re.sub(r"(?<!\\)'", '"', cleaned_text)

            open_braces = cleaned_text.count('{')
            close_braces = cleaned_text.count('}')
            if open_braces > close_braces:
                cleaned_text += '}' * (open_braces - close_braces)

            return json.loads(cleaned_text)
        except json.JSONDecodeError as e:
            print(f"JSON parsing failed: {e}")
            return {
                "error": "JSON parsing failed",
                "raw_response": response_text[:500] + "..." if len(response_text) > 500 else response_text
            }