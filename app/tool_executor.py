from app.tools.product_tool import ProductTool


class ToolExecutor:

    def __init__(self):
        self.product_tool = ProductTool()

    def execute(self, tool_name: str, arguments: dict):

        print(f"\n🔧 Executing: {tool_name}")
        print(arguments)

        if tool_name == "get_product":

            product = self.product_tool.get_product(
                arguments["product_name"]
            )

            if product:
                return product.model_dump()

            return {
                "found": False,
                "message": "Product not found."
            }

        raise ValueError(f"Unknown tool: {tool_name}")