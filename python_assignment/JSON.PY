"""Parse a JSON file represnting product details(name, pice, quantity) and display the details in a tabular format."""
import json

products_data = [
    {"name": "Laptop", "price": 80000, "quantity": 10},
    {"name": "Mouse", "price": 700, "quantity": 40},
    {"name": "Keyboard", "price": 4000, "quantity": 20}
]

file = open("products.json", "w")
json.dump(products_data, file, indent=4)
file.close()

print("JSON file created ✔️")


file = open("products.json", "r")
products = json.load(file)
file.close()

print("\n{:<15} {:<10} {:<10}".format("Name", "Price", "Quantity"))
print("-" * 40)

for product in products:
    print("{:<15} {:<10} {:<10}".format(
        product["name"],
        product["price"],
        product["quantity"]
    ))
