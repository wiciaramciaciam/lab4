zakupy = {
    "chleb": 5.50,
    "mleko": 3.20,
    "jajka": 8.00,
    "masło": 6.75,
    "ser": 12.30
}

print("Lista zakupów:")
for produkt, cena in zakupy.items():
    print(f"{produkt}: {cena} zł")

wydatki = sum(zakupy.values())
print("\nŁączne wydatki:", wydatki, "zł")