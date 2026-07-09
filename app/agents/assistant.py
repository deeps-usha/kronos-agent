from app.config import client

class Assistant:
    def chat(self, user_message: str) -> str:
        response = client.responses.create(
            model = "gpt-5.5",
            input=user_message,
        )

        return response.output_text