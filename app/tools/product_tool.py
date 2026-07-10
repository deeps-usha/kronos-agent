from typing import List
from app.models.product import Product

class ProductTool:
    """
    Simulates a product catalogue.

    Later this class will call a REST API instead of an in-memory list.
    """

    def __init__(self):
        self.products: List[str] = [
            Product(name="Kronos Bar", category="Chocolate", price=4.50),
            Product(name="Kronos Crunch", category="Chocolate", price=5.25),
            Product(name="Atlas Almond Clusters", category="Nuts", price=7.80),
            Product(name="Titan's Trail Mix", category="Trail Mix", price=8.10),
            Product(name="Titan's Trail Mix Bar", category="Trail Mix",price=5.80),
            Product(name="Zeus's Thunderbolt", category="Chocolate", price=6.20),
            Product(name="Helios Heat", category="Spicy", price=5.95),
            Product(name="Artemis Arrows",category= "Fruit", price=4.95),
            Product(name="Poseidon's Pearls", category="Candy", price=3.95),
        ]

    def validate_product(self, product_name : str) -> bool:
        return any(
            product.name.lower() == product_name.lower()
            for product in self.products
        )

    def get_product(self, product_name: str):
        for product in self.products:
            if product.name.lower() == product_name.lower():
                return product
        return None
