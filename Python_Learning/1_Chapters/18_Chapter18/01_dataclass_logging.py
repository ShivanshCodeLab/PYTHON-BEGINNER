from dataclasses import dataclass
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

@dataclass
class Product:
    name: str
    price: float
    in_stock: bool = True

item = Product("Laptop", 55000.0)
logging.info(f"Created product: {item}")
