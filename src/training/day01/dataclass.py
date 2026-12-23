from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Product:
    name: str
    price: int
    tags: list[str]


p = Product("Laptop", 50000, ["Electronics"])

# Case 1
print(p.price)

# Case 2
p.price = 60000

# Case 3
p.brand = "Dell"

# Case 4
p.tags.append("Gaming")

# Case 5
p.tags = ["Gaming"]

# Case 6
p = Product("Mobile", 20000, ["Electronics"])