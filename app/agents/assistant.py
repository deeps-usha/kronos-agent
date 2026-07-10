import json

from openai import OpenAI

from app.config import settings
from app.tool_executor import ToolExecutor
from app.tools.tool_definitions import GET_PRODUCT_TOOL


class Assistant:

    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.tool_executor = ToolExecutor()

    def ask(self, message: str):

        response = self.client.responses.create(
            model=settings.MODEL,
            input=message,
            tools=[GET_PRODUCT_TOOL]
        )

        print("\nOpenAI Output:")
        print(response.output)

        for item in response.output:

            if item.type == "function_call":
                print(f"\n🔧 Tool Requested: {item.name}")
                print(f"Arguments: {item.arguments}")
                arguments = json.loads(item.arguments)
                result = self.tool_executor.execute(
                    item.name,
                    arguments
                )
                follow_up = self.client.responses.create(
                    model=settings.MODEL,
                    previous_response_id=response.id,
                    input=[
                            {
                            "type": "function_call_output",
                            "call_id": item.call_id,
                            "output": json.dumps(result),
                            }
                        ],
)
                print("\nTool Result:")
                print(result)

                print("\nFinal Assistant Response:")
                print(follow_up.output_text)

        return response