from typing import List
from app.models.product import Product

class ProductTool:
    """
    Simulates a product catalogue.

    Later this class will call a REST API instead of an in-memory list.
    """

    def __init__(self):
        self.products: List[str] = [
            Product("Kronos Bar", "Chocolate", 4.50),
            Product("Kronos Crunch", "Chocolate", 5.25),
            Product("Atlas Almond Clusters", "Nuts", 7.80),
            Product("Titan's Trail Mix", "Trail Mix", 8.10),
            Product("Titan's Trail Mix Bar", "Trail Mix", 5.80),
            Product("Zeus's Thunderbolt", "Chocolate", 6.20),
            Product("Helios Heat", "Spicy", 5.95),
            Product("Artemis Arrows", "Fruit", 4.95),
            Product("Poseidon's Pearls", "Candy", 3.95),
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
