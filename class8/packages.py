# python3 packages.py
class Package:
    def __init__(self, number,sender,recipient,weight):
        self.number = number
        self.sender = sender
        self.recipient = recipient
        self.weight = weight

    def __str__(self):
        return f"Packages: {self.number} {self.sender} to {self.recipient} {self.weight}kg"

    def cost_per_kg(self, cost_per_kg):
        return self.weight * cost_per_kg


def main():
    packages = [
        Package(number=2, sender="Alice", recipient="Bob", weight=10),
        Package(number=2, sender="Bob", recipient="Chairle", weight=5),
    ]

    for package in packages:
        # print(package)
        print(f"Packages: {package.number} {package.sender} to {package.recipient} {package.weight}kg and the cost is {package.cost_per_kg(2)}")

main()