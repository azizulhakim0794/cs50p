# python3 food.py

class Food():

    base_hearts = 1

    def __init__(self, ingedients):
        self.ingedients = ingedients
        self.hearts = Food.caculate_hearts(ingedients)

    @classmethod
    def caculate_hearts(cls, ingedients):
        hearts = cls.base_hearts


        for _ in ingedients:
            hearts+=1
        
        return hearts
    
    @classmethod
    def from_nothing(cls, hearts):
        food = cls(ingedients=[])
        food.hearts = hearts
        return food


def main():
    mashroom_skewer = Food(ingedients=["Apple", "Banana"])
    mashroom_skewer = Food.from_nothing(hearts=2)

    print(f"the playes heart count {mashroom_skewer.hearts}")

main()