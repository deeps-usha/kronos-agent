from app.tools.product_tool import ProductTool


class ToolExecutor:

    def __init__(self):

        self.product_tool = ProductTool()

    def execute(self, tool_name: str, arguments: dict):

        if tool_name == "get_product":

            return self.product_tool.get_product(
                arguments["product_name"]
            )

        raise ValueError(f"Unknown tool: {tool_name}")