prices = {"resistor": 0.5, "capacitor": 1.2, "transistor": 2.0, "LED": 0.8}
prices["LED"] = 1.0
prices["diode"] = 0.3
del prices["transistor"]
print(prices)

print(prices.get("inductor", 0.0))
print("resistor" in prices)

cheap = {item: price for item, price in prices.items() if price < 1.0}
print(cheap)
print(sum(prices.values()))
