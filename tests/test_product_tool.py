from app.tools.product_tool import ProductTool


def test_validate_existing_product():

    tool = ProductTool()

    assert tool.validate_product("Kronos Crunch")


def test_validate_invalid_product():

    tool = ProductTool()

    assert not tool.validate_product("Mars Bar")


def test_get_product():

    tool = ProductTool()

    product = tool.get_product("Kronos Crunch")

    assert product is not None
    assert product.name == "Kronos Crunch"