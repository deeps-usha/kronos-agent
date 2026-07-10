GET_PRODUCT_TOOL = {
    "type": "function",
    "name": "get_product",
    "description": "Retrieve information about a Kronos Candies product.",
    "parameters": {
        "type": "object",
        "properties": {
            "product_name": {
                "type": "string",
                "description": "The name of the product."
            }
        },
        "required": ["product_name"],
        "additionalProperties": False
    },
    "strict": True
}