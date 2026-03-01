import ollama
import json
import os

class AIEngine:
    def __init__(self):
        self.config = self._load_config()
        self.enabled = self.config.get("settings", {}).get("ollama_enabled", True)
        self.model = self.config.get("settings", {}).get("ollama_model", "llama3.1")
        self.system_prompt = (
            "You are an AI assistant integrated into a Windows PC Control Automation System. "
            "Your goal is to help the user with their queries. If the query seems like a system command "
            "(e.g., opening an app, controlling media, system info), acknowledge it briefly. "
            "If it's a general question, provide a concise and helpful answer. "
            "Keep responses short and suitable for text-to-speech."
        )

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return json.load(f)
        return {}

    def chat(self, user_input):
        """Sends user input to Ollama and returns the response."""
        if not self.enabled:
            return "AI integration is currently disabled."
        
        try:
            response = ollama.chat(model=self.model, messages=[
                {'role': 'system', 'content': self.system_prompt},
                {'role': 'user', 'content': user_input},
            ])
            return response['message']['content']
        except Exception as e:
            return f"I encountered an error connecting to Ollama: {str(e)}"

if __name__ == "__main__":
    # Quick test
    ai = AIEngine()
    # print(ai.chat("Hello, who are you?"))
