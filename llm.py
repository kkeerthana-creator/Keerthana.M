import requests

class LocalLLM:
    def analyze(self, code, language):
        prompt = f"""
You are an expert debugging assistant.

Language: {language}

Code:
{code}

Give output exactly in this format:

Error:
Fix:
Corrected Code:
Explanation:
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            }
        )

        text = response.json()["response"]

        parts = text.split("\n")

        return {
            "error": parts[0] if len(parts) > 0 else "",
            "fix": parts[1] if len(parts) > 1 else "",
            "corrected_code": parts[2] if len(parts) > 2 else "",
            "explanation": "\n".join(parts[3:]) if len(parts) > 3 else ""
        }
