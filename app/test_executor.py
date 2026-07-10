from app.tool_executor import ToolExecutor

executor = ToolExecutor()

product = executor.execute(
    "get_product",
    {
        "product_name": "Kronos Crunch"
    }
)

print(product)